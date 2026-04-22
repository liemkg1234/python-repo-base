import logging

from common.s3 import S3Handler
from config.env import settings
from fastapi import APIRouter, HTTPException
from schemas.chat import ChatImageRequest
from services.search_product.agent_chat import AgentChatSearchProductService

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/chat/search-product")
async def chat_search_product(request: ChatImageRequest):
    """
    Chat endpoint with optional image input, supports streaming.

    Parameters:

        - query (str): User's query
        - image_urls (list[str]): Optional, image urls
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
        # Validate image_urls
        s3h = S3Handler(
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_DEFAULT_REGION,
            default_bucket=settings.S3_BUCKET_NAME,
        )
        if request.image_urls:
            for image_url in request.image_urls:
                s3h.validate(
                    url_or_key=image_url,
                    allowed_content_type=['image/png', 'image/jpeg', 'image/webp'],
                    max_size= 50 * 1024 * 1024, # 50MB
                )

        return await AgentChatSearchProductService.chat(request)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        logger.exception("Error while /chat")
        raise HTTPException(status_code=500, detail="Internal server error")
