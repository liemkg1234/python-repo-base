import os

from agno.models.openai import OpenAILike

# LLM
llm = OpenAILike(
    id=os.environ.get("CHAT_MODEL"),
    base_url=os.environ.get("AI_GATEWAY_BASE_URL"),
    api_key=os.environ.get("AI_GATEWAY_API_KEY"),

    # Settings
    temperature=0.5,
)
