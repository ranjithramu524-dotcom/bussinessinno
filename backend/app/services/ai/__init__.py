import os
from app.config import settings
from app.services.ai.provider import BaseAIProvider
from app.services.ai.mock import MockAIProvider
from app.services.ai.gemini import GeminiAIProvider

def get_ai_provider() -> BaseAIProvider:
    if settings.GEMINI_API_KEY and len(settings.GEMINI_API_KEY.strip()) > 5:
        return GeminiAIProvider(api_key=settings.GEMINI_API_KEY.strip())
    return MockAIProvider()

def get_ai_mode_status() -> dict:
    if settings.GEMINI_API_KEY and len(settings.GEMINI_API_KEY.strip()) > 5:
        return {"mode": "Gemini", "is_demo": False, "provider": "Google Gemini 1.5"}
    return {"mode": "Demo", "is_demo": True, "provider": "MockAIProvider (Local Rural Intelligence Engine)"}
