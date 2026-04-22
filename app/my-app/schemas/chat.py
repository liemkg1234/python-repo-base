import uuid
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, field_validator


class UserInfo(BaseModel):
    user_id: str = Field(..., description="Unique user ID")
    user_name: Optional[str] = Field(None, description="User display name")
    session_id: str = Field(..., description="Conversation session ID")


class TracingInfo(BaseModel):
    trace_id: str = Field(default_factory=lambda: uuid.uuid4().hex, description="Trace ID for distributed tracing")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Custom metadata for debugging or analytics")


class ChatRequest(BaseModel):
    """Incoming chat request schema"""
    query: str = Field(..., description="User's query")
    stream: bool = Field(True, description="Enable stream mode or not")

    user: UserInfo
    tracing: TracingInfo = Field(default_factory=TracingInfo)

    @field_validator("query")
    def validate_query_not_empty(cls, v):
        if not v.strip():
            raise ValueError("query cannot be null or empty")
        return v

    model_config = {
        "json_schema_extra": {
            "example": {
                "query": "Hello, how can you help me?",
                "stream": True,
                "user": {
                    "user_id": "user123",
                    "user_name": "User123",
                    "session_id": "Session123"
                },
                "tracing": {
                    "trace_id": "f3a8d97b9c274c2e9dd648b711e221e5",
                    "metadata": {"source": "Swagger API"}
                }
            }
        }
    }

class ChatImageRequest(ChatRequest):
    """Incoming chat request schema with form data"""
    image_urls: Optional[List[str]] = Field(default=[])

    model_config = {
        "json_schema_extra": {
            "example": {
                "query": "Analyze this image for me.",
                "image_urls": ["https://example.com/image.png"],
                "stream": True,
                "user": {
                    "user_id": "user123_image",
                    "user_name": "User123_image",
                    "session_id": "Session123_image"
                },
                "tracing": {
                    "trace_id": "f3a8d97b9c274c2e9dd648b711e221e5",
                    "metadata": {"source": "Swagger API"}
                }
            }
        }
    }


class ChatResponse(BaseModel):
    content: str = Field(..., description="Content response of Chatbot")
