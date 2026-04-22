import logging
from typing import List

from fastapi import APIRouter, Body, File, HTTPException, UploadFile
from schemas.chat_image import ChatImageUploadRequest, ChatRequestFormData
from services.search_product.agent_chat import AgentChatSearchProductService

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/chat-image/search-product")
async def chat_image_search_product(
        request: ChatRequestFormData = Body(...),
        files: List[UploadFile] = File(...),
):
    """
    Chat endpoint with image file upload (multipart/form-data), supports streaming.

    Parameters: (multipart/form-data)

        - files (list): Optional, default is []

        - query (str): User's query
        - stream (bool): Optional, default is False

        - user (dict): User Info

            - user_id (str): Required
            - user_name (str): Optional
            - session_id (str): Required

        - tracing (dict): Optional, If you want tracing:

            - tracing_id (str): Optional, default is uuid.uuid4().hex
            - metadata (dict): Optional, default is {}, is extra metadata when tracing

    """
    try:
        # Validate images
        if not files:
            raise ValueError("No images provided")
        # Validate images types (PNG, JPEG, WebP)
        images_types = ['image/png', 'image/jpeg', 'image/webp']
        for file in files:
            if file.content_type not in images_types:
                raise ValueError(f"Invalid image format. Only {images_types} formats are supported (current format is '{file.content_type}')")


        request_with_images = ChatImageUploadRequest(**request.dict(), files=files)
        return await AgentChatSearchProductService.chat(request_with_images)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        logger.exception("Error while /chat")
        raise HTTPException(status_code=500, detail="Internal server error")
