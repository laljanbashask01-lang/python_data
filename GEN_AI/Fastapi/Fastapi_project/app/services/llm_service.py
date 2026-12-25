"""
Concepts covered: Service layer pattern, async HTTP calls,
dependency injection, external API integration (Google Gemini REST)
"""
import httpx
import ssl
from fastapi import Depends

from app.config import Settings, get_settings
from app.models import ChatResponse, Message


class LLMService:
    """Service that communicates with Google Gemini via REST API"""

    def __init__(self, settings: Settings):
        self.api_key = settings.llm_api_key
        self.api_url = settings.llm_api_url
        self.model_name = settings.llm_model

    async def get_completion(
        self, message: str, history: list[Message]
    ) -> ChatResponse:
        """Call Gemini REST API and return structured response"""

        # Build Gemini-format contents
        contents = []
        for m in history:
            role = "user" if m.role == "user" else "model"
            contents.append({"role": role, "parts": [{"text": m.content}]})
        contents.append({"role": "user", "parts": [{"text": message}]})

        payload = {"contents": contents}
        url = f"{self.api_url}?key={self.api_key}"

        # Disable SSL verification (corporate/proxy env workaround)
        async with httpx.AsyncClient(
            timeout=60.0, verify=False
        ) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            data = response.json()

        reply = data["candidates"][0]["content"]["parts"][0]["text"]
        usage = data.get("usageMetadata")

        return ChatResponse(
            reply=reply, model=self.model_name, usage=usage
        )


def get_llm_service(settings: Settings = Depends(get_settings)) -> LLMService:
    """FastAPI dependency that provides LLMService instance"""
    return LLMService(settings)
