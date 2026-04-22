import json
import logging
import time
import uuid
from textwrap import dedent

from common.detect_language import SupportedLanguage, detect_language
from common.openai import MetadataTracing, OpenAIWithTracing, TracingRequest
from config.env import settings
from fastapi.responses import StreamingResponse
from schemas.chat import ChatRequest, ChatResponse, Message

logger = logging.getLogger(__name__)


class ChatSearchProductService(object):
    __instance = None

    @staticmethod
    def chat(request: ChatRequest):
        """
        Chat function.

        Workflow:
            If find product:
                1. Query Encoding: User Question -> Content to search (Using LLM)
                2. Get List Products from API
                3. Get Product Matched with User Question (Using Cosine Similarity)
                4. Add into System Prompt
                5. Tracing
                6. Chat
            Else:
                Direct chat with system prompt.
        """
        logger.debug(f"Received Chat Search Product request: {request}")
        try:
            # 1. Query Encoding
            # user_input = request.messages[-1].content
            # queries = ChatSearchProductService._query_encoding(user_input)
            #
            # # 2. Get List Products from API
            # ebay_products = ChatSearchProductService._get_ebay_products(queries)
            #
            # # 3. Get Product Matched with User Question (Using Cosine Similarity)
            # matched_products = ChatSearchProductService._get_matched_products(ebay_products, user_input)

            # 4. Add into System Prompt
            product_content = "No products found."
            messages = [
                Message(role="system", content=_sys_prompt(product_content)),
            ]
            messages.extend(request.messages[-20:])

            # Detect language
            user_input = request.messages[-1].content
            language = detect_language(user_input)
            logger.debug(f"Detected language: {language.display_name}")
            if language != SupportedLanguage.UNKNOWN:
                messages[-1].content = (
                    f"Respond in {language.name.title()} language.\n"
                    f"User input: {user_input}"
                )

            logger.debug(f"{settings.PROJECT_NAME} Chatbot Messages: {messages}")

            # 5. Define tracing
            tracing_request = TracingRequest(
                name=f"{settings.PROJECT_NAME}-search-product",
                tracing_id=request.tracing.trace_id,
                metadata=MetadataTracing(
                    langfuse_session_id=request.user.session_id,
                    langfuse_user_id=request.user.user_id,
                    langfuse_tags=["chat-search-product"],
                    # extra
                    **(request.tracing.metadata or {}),
                )
            )

            # 6. Chat
            # Non Streaming
            if not request.stream:
                return _chat_non_stream(messages, tracing_request)
            # Streaming
            else:
                return StreamingResponse(
                    _chat_stream(messages, tracing_request),
                    media_type="text/event-stream",
                    headers={
                        "Cache-Control": "no-cache",
                        "Connection": "keep-alive",
                        "Content-Type": "text/event-stream",
                        "Access-Control-Allow-Origin": "*",
                        "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
                        "Access-Control-Allow-Headers": "Content-Type, Authorization",
                    }
                )

        except ValueError as e:
            logger.warning(f"User Error: {e}")
            raise ValueError(e)
        except Exception as e:
            logger.exception(f"Server Error: {e}")
            raise Exception("Internal Server Error")

    @staticmethod
    def _query_encoding(user_input: str) -> list[str]:
        return []

    @staticmethod
    def _get_products(queries: list[str]) -> list[dict]:
        return []

    @staticmethod
    def _get_matched_products(products: list[dict], user_input: str) -> list[dict]:
        return []


def _chat_non_stream(messages: list, tracing_request: TracingRequest) -> dict:
    # Chat
    openai = OpenAIWithTracing(
        base_url=settings.AI_GATEWAY_BASE_URL,
        api_key=settings.AI_GATEWAY_API_KEY,
    )
    completion = openai.chat.completions.parse(
        model=settings.CHAT_MODEL,
        messages=messages,
        response_format=ChatResponse,
        # Tracing
        name=tracing_request.name,
        # Trace ID
        trace_id=tracing_request.tracing_id,
        # Metadata
        metadata=tracing_request.get_dict_metadata(),
    )

    event: ChatResponse = completion.choices[0].message.parsed

    response = event.model_dump()
    response['tracing_id'] = tracing_request.tracing_id
    return response


def _chat_stream(messages: list, tracing_request: TracingRequest):
    # Chat
    openai = OpenAIWithTracing(
        base_url=settings.AI_GATEWAY_BASE_URL,
        api_key=settings.AI_GATEWAY_API_KEY,
    )
    llm = settings.CHAT_MODEL
    stream = openai.chat.completions.create(
        model=llm,
        messages=messages,
        stream=True,
        stream_options={"include_usage": True},

        # Tracing
        name=tracing_request.name,
        # Trace ID
        trace_id=tracing_request.tracing_id,
        # Metadata
        metadata=tracing_request.get_dict_metadata(),
    )

    # Streaming
    completion_id = f"{settings.PROJECT_NAME}-{uuid.uuid4().hex[:29]}"
    created_time = int(time.time())

    # First chunk
    first_chunk = {
        "id": completion_id,
        "object": "chat.completion.chunk",
        "created": created_time,
        "model": llm,
        "choices": [{
            "index": 0,
            "delta": {"role": "assistant", "content": ""},
            "finish_reason": None
        }],
    }
    yield f"data: {json.dumps(first_chunk, ensure_ascii=False)}\n\n"

    # Stream content from OpenAI
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content

            # Format chunk response
            chunk_response = {
                "id": completion_id,
                "object": "chat.completion.chunk",
                "created": created_time,
                "model": settings.DRPROMPT_MODEL,
                "choices": [{
                    "index": 0,
                    "delta": {"content": content},
                    "finish_reason": None
                }],
            }

            yield f"data: {json.dumps(chunk_response, ensure_ascii=False)}\n\n"

        # Usage chunk
        if getattr(chunk, "usage", None):
            usage_chunk = {
                "id": completion_id,
                "object": "chat.completion.chunk",
                "created": created_time,
                "model": llm,
                "choices": [],
                "usage": chunk.usage.model_dump() if hasattr(chunk.usage, "model_dump") else chunk.usage,
            }
            yield f"data: {json.dumps(usage_chunk, ensure_ascii=False)}\n\n"

        # Final chunk
        if chunk.choices[0].finish_reason is not None:
            final_chunk = {
                "id": completion_id,
                "object": "chat.completion.chunk",
                "created": created_time,
                "model": llm,
                "choices": [{
                    "index": 0,
                    "delta": {},
                    "finish_reason": chunk.choices[0].finish_reason
                }],
            }
            yield f"data: {json.dumps(final_chunk, ensure_ascii=False)}\n\n"

    # Finish chunk
    yield "data: [DONE]\n\n"


def _sys_prompt(product_content: str) -> str:
    sys_prompt = dedent("""
    You are a helpful AI assistant.
    """).strip()

    return sys_prompt
