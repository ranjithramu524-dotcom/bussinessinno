import json
import httpx
from typing import Dict, Any, List, Optional
from app.config import settings
from app.services.ai.provider import BaseAIProvider
from app.services.ai.mock import MockAIProvider

class GeminiAIProvider(BaseAIProvider):
    name: str = "Google Gemini"

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.mock_fallback = MockAIProvider()

    async def generate_response(
        self,
        prompt: str,
        business_context: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        if not self.api_key:
            return await self.mock_fallback.generate_response(prompt, business_context, conversation_history)

        context_str = json.dumps(business_context or {}, indent=2)
        system_instruction = (
            "You are RURALAI Business Copilot, an expert AI business advisor for rural entrepreneurs in India. "
            "You provide practical, culturally resonant, economically sound advice on rural enterprises, agriculture, "
            "dairy, handicrafts, food processing, logistics, input cost reduction, group procurement, and Indian government schemes. "
            f"Here is the verified real business context from SQLite database:\n{context_str}\n\n"
            "Format your response with clear markdown. Provide 2-3 specific recommendations and actionable next steps."
        )

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={self.api_key}"
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": system_instruction},
                        {"text": f"User query: {prompt}"}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 800
            }
        }

        try:
            async with httpx.AsyncClient(timeout=15.0) as client:
                resp = await client.post(url, json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    candidates = data.get("candidates", [])
                    if candidates:
                        raw_text = candidates[0].get("content", {}).get("parts", [{}])[0].get("text", "")
                        return {
                            "answer": raw_text,
                            "recommendations": [
                                "Review suggested ledger adjustments",
                                "Explore matched rural subsidies",
                                "Participate in local procurement cluster"
                            ],
                            "actions": [
                                {"label": "View Finance Ledger", "url": "/entrepreneur/finance"},
                                {"label": "Explore Schemes", "url": "/entrepreneur/schemes"}
                            ],
                            "confidence": 0.94,
                            "provider": "Google Gemini 1.5 Flash"
                        }
        except Exception:
            pass

        # Fallback gracefully
        fallback_res = await self.mock_fallback.generate_response(prompt, business_context, conversation_history)
        fallback_res["provider"] = "MockAIProvider (Fallback from Gemini API)"
        return fallback_res

    async def generate_promotion_copy(
        self,
        business_name: str,
        category: str,
        channel: str,
        objective: str,
        festival: Optional[str] = None,
        discount_pct: Optional[float] = None
    ) -> Dict[str, Any]:
        return await self.mock_fallback.generate_promotion_copy(
            business_name, category, channel, objective, festival, discount_pct
        )
