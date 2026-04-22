"""API client for communicating with the backend."""
import json
import os
from typing import Dict, Generator, List, Union

import requests
import streamlit as st

BASE_URL = "http://my-app:8000/api"
API_KEY = os.getenv("API_SECRET_KEY", None)
HEADERS = {}
if API_KEY:
    HEADERS["Authorization"] = f"Bearer {API_KEY}"


def get_examples(language: str) -> dict:
    """Fetch example questions from the API."""
    try:
        response = requests.get(
            f"{BASE_URL}/dr_stat/example/chat_search/questions/{language}",
            headers=HEADERS,
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.sidebar.error(f"Error when get example questions: {e}")
        return {}


def send_chat_image_message(
        image_files: List[bytes],
        messages: List[Dict[str, str]],
        session_id: str,
        user_id: str,
        stream: bool = False,
) -> Union[str, Generator[str, None, None]]:
    """
    Send chat + image message to the API and return response.

    Args:
        image_files: List of uploaded image objects (st.file_uploader outputs)
        messages: Conversation messages
        session_id: Session ID
        user_id: User ID
        stream: Whether to use streaming response
    """
    payload = {
        "query": messages[-1]["content"],
        "stream": stream,
        "user": {
            "user_id": user_id,
            "session_id": session_id,
            "user_name": user_id,
        },
        "tracing": {
            "metadata": {"source": "Streamlit Demo"},
        },
    }

    if stream:
        return _handle_stream_image_response(payload, image_files)
    else:
        return _handle_regular_image_response(payload, image_files)


def _handle_regular_image_response(payload: dict, image_files: List[bytes]) -> str:
    """Handle non-streaming response with image upload"""
    try:
        files = []
        for file in image_files or []:
            files.append(
                ("files", (file.name, file.getvalue(), file.type or "image/png"))
            )

        # ⚡ multipart: request field = JSON string, no content-type
        form_data = {"request": (None, json.dumps(payload))}

        response = requests.post(
            f"{BASE_URL}/chat/chat-image",
            files=files,
            data=form_data,
            headers=HEADERS,
        )

        try:
            response.raise_for_status()
        except requests.HTTPError:
            try:
                error_body = response.json()
            except Exception:
                error_body = response.text
            return f"HTTPError {response.status_code}: {error_body}"

        data = response.json()
        return data.get("content", "No response content.")
    except Exception as e:
        return f"Error when calling image API: {e}"


def _handle_stream_image_response(payload: dict, image_files: List[bytes]) -> Generator[str, None, None]:
    """Handle streaming SSE response with image upload"""
    try:
        files = []
        for file in image_files or []:
            files.append(
                ("files", (file.name, file.getvalue(), file.type or "image/png"))
            )

        form_data = {"request": (None, json.dumps(payload))}

        response = requests.post(
            f"{BASE_URL}/chat/chat-image",
            data=form_data,
            files=files,
            stream=True,
            headers={
                "Accept": "text/event-stream",
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                **HEADERS,
            },
        )

        try:
            response.raise_for_status()
        except requests.HTTPError:
            try:
                error_body = response.json()
            except Exception:
                error_body = response.text
            yield f"HTTPError {response.status_code}: {error_body}"
            return

        response.encoding = "utf-8"

        for line in response.iter_lines(decode_unicode=True):
            if not line:
                continue
            if line.startswith("data: "):
                data_content = line[6:].strip()
                if data_content == "[DONE]":
                    break

                try:
                    chunk_data = json.loads(data_content)
                    if (
                            chunk_data.get("choices")
                            and chunk_data["choices"][0].get("delta")
                            and chunk_data["choices"][0]["delta"].get("content")
                    ):
                        content = chunk_data["choices"][0]["delta"]["content"]
                        if isinstance(content, bytes):
                            content = content.decode("utf-8")
                        yield content
                except (json.JSONDecodeError, UnicodeDecodeError):
                    continue

    except Exception as e:
        yield f"Error when streaming image API: {e}"
