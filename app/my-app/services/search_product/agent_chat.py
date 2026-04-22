import asyncio
import json
import logging
import os
import time
import uuid
from io import BytesIO
from pathlib import Path
from typing import AsyncGenerator, Union

import httpx
from common.agno_client.agno_agent_os_client import AuthenticatedClient
from common.agno_client.agno_agent_os_client.api.agents import create_agent_run
from common.agno_client.agno_agent_os_client.models import BodyCreateAgentRun
from common.agno_client.agno_agent_os_client.types import File
from common.detect_language import SupportedLanguage, detect_language
from common.s3 import S3Handler
from config.env import settings
from fastapi.responses import StreamingResponse
from PIL import Image
from schemas.chat import ChatImageRequest, ChatResponse
from schemas.chat_image import ChatImageUploadRequest

logger = logging.getLogger(__name__)



class AgentChatSearchProductService(object):
    __instance = None

    @staticmethod
    async def chat(request: Union[ChatImageRequest, ChatImageUploadRequest]) -> Union[StreamingResponse, ChatResponse]:
        """
        Chat with the agent, with and without streaming.
        Supports image input.

        Workflow:
            1. Detect language and prepare user input
            2. Prepare request body
            3. Add images if present
            4. Handle streaming vs non-streaming
        """
        logger.debug(f"Received Agent Chat Search Product request: {request}")

        try:
            # 1. Detect language & prepare message
            user_input = request.query
            language = detect_language(user_input)
            if language != SupportedLanguage.UNKNOWN:
                user_input = f"Respond in {language.name.title()} language.\nUser input: {user_input}"
            logger.debug(f"{settings.PROJECT_NAME} Chatbot message: {user_input}")

            # 2. Prepare request body
            body = BodyCreateAgentRun(
                message=user_input,
                stream=request.stream,
                session_id=request.user.session_id,
                user_id=request.user.user_id,
            )

            # 3. Add images if present
            if isinstance(request, ChatImageRequest):
                request: ChatImageRequest = request
                if request.image_urls:
                    root_folder = Path(settings.APP_PUBLIC_DIR) / "files" / "search_product" / request.user.user_id / request.user.session_id
                    s3h = S3Handler(
                        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
                        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
                        region_name=settings.AWS_DEFAULT_REGION,
                        default_bucket=settings.S3_BUCKET_NAME,
                    )
                    image_paths = [
                        s3h.download(image_url, root_folder)
                        for image_url in request.image_urls
                    ]

                    files = [
                        File(
                            payload=preprocess_image(open(path, "rb").read()),
                            file_name=os.path.splitext(os.path.basename(path))[0] + ".png",
                            mime_type="image/png"
                        )
                        for path in image_paths
                    ]
                    body.files = files

            elif isinstance(request, ChatImageUploadRequest):
                request: ChatImageUploadRequest = request
                files = [
                    File(
                        payload=preprocess_image(await f.read()),
                        file_name=os.path.splitext(f.filename)[0] + ".png",
                        mime_type="image/png"
                    )
                    for f in request.files
                ]
                body.files = files

            else:
                logger.warning("No images provided")

            # 4. Handle streaming vs non-streaming
            agent_id = settings.EXAMPLE_AGENT_ID
            if request.stream:
                return StreamingResponse(
                    AgentChatSearchProductService._chat_stream(body=body, agent_id=agent_id),
                    media_type="text/event-stream",
                    headers={
                        "Cache-Control": "no-cache",
                        "Connection": "keep-alive",
                        "Content-Type": "text/event-stream",
                        "Access-Control-Allow-Origin": "*",
                        "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
                        "Access-Control-Allow-Headers": "Content-Type, Authorization",
                        "X-Accel-Buffering": "no",  # Disable nginx buffering
                    }
                )
            else:
                return await AgentChatSearchProductService._handle_non_streaming(body=body, agent_id=agent_id)

        except ValueError as e:
            logger.warning(f"User Error: {e}")
            raise ValueError(str(e))
        except Exception as e:
            logger.exception(f"Server Error: {e}")
            raise Exception("Internal Server Error")

    @staticmethod
    async def _chat_stream(body: BodyCreateAgentRun, agent_id: str) -> AsyncGenerator[str, None]:
        """
        Stream chat completion chunks in OpenAI-compatible format.
        """
        # Generate unique completion ID
        completion_id = f"{settings.PROJECT_NAME}-agent-{uuid.uuid4().hex[:24]}"
        created_time = int(time.time())
        model_name = agent_id

        # First chunk - role announcement
        first_chunk = {
            "id": completion_id,
            "object": "chat.completion.chunk",
            "created": created_time,
            "model": model_name,
            "choices": [{
                "index": 0,
                "delta": {"role": "assistant", "content": ""},
                "finish_reason": None
            }],
        }
        yield f"data: {json.dumps(first_chunk, ensure_ascii=False)}\n\n"

        try:
            # Use httpx AsyncClient for streaming
            # Don't rely on generated client's httpx instance as it may be sync
            agent_url = f"{settings.AGENT_SERVER_BASE_URL}/agents/{agent_id}/runs"
            headers = {
                "Authorization": f"Bearer {settings.AGENT_SERVER_API_KEY}",
            }

            # Prepare form data
            form_data = {
                "message": body.message,
                "stream": "true",
            }
            if body.session_id:
                form_data["session_id"] = body.session_id
            if body.user_id:
                form_data["user_id"] = body.user_id

            files = None
            if body.files:
                files = [
                    ("files", (f.file_name, f.payload.getvalue(), f.mime_type))
                    for f in body.files
                ]
            # Stream from agent server using httpx AsyncClient
            async with httpx.AsyncClient(timeout=None) as http_client:
                async with http_client.stream(
                        "POST",
                        agent_url,
                        data=form_data,
                        files=files,
                        headers=headers,
                ) as response:
                    response.raise_for_status()

                    async for line in response.aiter_lines():
                        if not line or not line.startswith("data: "):
                            continue

                        data_str = line[len("data: "):].strip()

                        # Skip done signal from upstream
                        if data_str == "[DONE]":
                            continue

                        try:
                            data_json = json.loads(data_str)
                            # Skip chunks that are not content events (of Agno Agent)
                            if data_json.get("event") != "RunContent":
                                continue

                            # Extract content from agent response
                            # Adjust based on your agent's actual response format
                            content = None
                            if isinstance(data_json, dict):
                                # Try common fields
                                content = (
                                        data_json.get("content") or
                                        data_json.get("delta", {}).get("content") or
                                        data_json.get("text")
                                )

                            if content:
                                # Format as OpenAI-compatible chunk
                                chunk_response = {
                                    "id": completion_id,
                                    "object": "chat.completion.chunk",
                                    "created": created_time,
                                    "model": model_name,
                                    "choices": [{
                                        "index": 0,
                                        "delta": {"content": content},
                                        "finish_reason": None
                                    }],
                                }
                                yield f"data: {json.dumps(chunk_response, ensure_ascii=False)}\n\n"

                            # Handle usage info if present
                            if "usage" in data_json:
                                usage_chunk = {
                                    "id": completion_id,
                                    "object": "chat.completion.chunk",
                                    "created": created_time,
                                    "model": model_name,
                                    "choices": [],
                                    "usage": data_json["usage"],
                                }
                                yield f"data: {json.dumps(usage_chunk, ensure_ascii=False)}\n\n"

                            # Handle finish reason if present
                            finish_reason = data_json.get("finish_reason")
                            if finish_reason:
                                final_chunk = {
                                    "id": completion_id,
                                    "object": "chat.completion.chunk",
                                    "created": created_time,
                                    "model": model_name,
                                    "choices": [{
                                        "index": 0,
                                        "delta": {},
                                        "finish_reason": finish_reason
                                    }],
                                }
                                yield f"data: {json.dumps(final_chunk, ensure_ascii=False)}\n\n"

                        except json.JSONDecodeError:
                            logger.warning(f"Failed to parse SSE data: {data_str}")
                            # Still try to send it as content
                            chunk_response = {
                                "id": completion_id,
                                "object": "chat.completion.chunk",
                                "created": created_time,
                                "model": model_name,
                                "choices": [{
                                    "index": 0,
                                    "delta": {"content": data_str},
                                    "finish_reason": None
                                }],
                            }
                            yield f"data: {json.dumps(chunk_response, ensure_ascii=False)}\n\n"

            # Send final stop chunk if not already sent
            final_chunk = {
                "id": completion_id,
                "object": "chat.completion.chunk",
                "created": created_time,
                "model": model_name,
                "choices": [{
                    "index": 0,
                    "delta": {},
                    "finish_reason": "stop"
                }],
            }
            yield f"data: {json.dumps(final_chunk, ensure_ascii=False)}\n\n"

        except Exception as e:
            logger.exception(f"Error during streaming: {e}")
            # Send error chunk
            error_chunk = {
                "id": completion_id,
                "object": "chat.completion.chunk",
                "created": created_time,
                "model": model_name,
                "choices": [{
                    "index": 0,
                    "delta": {"content": f"\n\n[Error: {str(e)}]"},
                    "finish_reason": "error"
                }],
            }
            yield f"data: {json.dumps(error_chunk, ensure_ascii=False)}\n\n"

        # Finish signal
        await asyncio.sleep(3)
        yield "data: [DONE]\n\n"

    @staticmethod
    async def _handle_non_streaming(body: BodyCreateAgentRun, agent_id: str) -> ChatResponse:
        """Handle non-streaming response using OpenAPI client"""

        async with AuthenticatedClient(base_url=settings.AGENT_SERVER_BASE_URL, token=settings.AGENT_SERVER_API_KEY) as client:
            response = await create_agent_run.asyncio_detailed(
                client=client,
                agent_id=agent_id,
                body=body,
            )

        # Better error handling
        if response.status_code != 200:
            logger.error(f"Agent server returned status {response.status_code}")
            raise Exception(f"Agent server error: {response.status_code}")

        if response.parsed and isinstance(response.parsed, dict):
            content = response.parsed.get("content", "")
        else:
            content = str(response.parsed) if response.parsed else ""

        return ChatResponse(content=content)


def preprocess_image(file_bytes: bytes, target_long_edge: int = 784) -> BytesIO:
    img = Image.open(BytesIO(file_bytes)).convert("RGB")

    # Resize
    width, height = img.size
    if width >= height:
        new_width = target_long_edge
        new_height = int(height * (target_long_edge / width))
    else:
        new_height = target_long_edge
        new_width = int(width * (target_long_edge / height))

    img = img.resize((new_width, new_height), Image.LANCZOS)

    # Save to PNG
    output = BytesIO()
    img.save(output, format="PNG")
    output.seek(0)

    return output
