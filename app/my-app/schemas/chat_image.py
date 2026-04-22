import json
from io import BytesIO
from typing import List

from fastapi import UploadFile
from PIL import Image
from pydantic import Field, model_validator
from schemas.chat import ChatRequest


class ChatRequestFormData(ChatRequest):
    """Incoming chat request schema with form data"""

    model_config = {
        "json_schema_extra": {
            "example": {
                "query": "Tư vấn giúp tôi outfit phù hợp với ảnh",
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

    @model_validator(mode='before')
    @classmethod
    def validate_to_json(cls, value):
        if isinstance(value, str):
            return json.loads(value)
        return value


class ChatImageUploadRequest(ChatRequest):
    files: List[UploadFile] = Field(default_factory=list)

    model_config = {
        "arbitrary_types_allowed": True
    }

    @model_validator(mode='before')
    def auto_resize_images(cls, values):
        target_long_edge = 784
        files = values.get("files", [])
        resized_files: List[UploadFile] = []

        for file in files:
            image = Image.open(file.file)

            width, height = image.size
            if width >= height:
                new_width = target_long_edge
                new_height = int(height * (target_long_edge / width))
            else:
                new_height = target_long_edge
                new_width = int(width * (target_long_edge / height))

            image = image.resize((new_width, new_height), Image.LANCZOS)

            img_byte_arr = BytesIO()
            image_format = image.format or "PNG"
            image.save(img_byte_arr, format=image_format)
            img_byte_arr.seek(0)

            resized_file = UploadFile(
                filename=file.filename,
                file=img_byte_arr,
            )
            resized_files.append(resized_file)

        values["files"] = resized_files
        return values
