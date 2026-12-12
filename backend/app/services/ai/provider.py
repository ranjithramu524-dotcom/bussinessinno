from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional

class BaseAIProvider(ABC):
    name: str = "BaseAIProvider"

    @abstractmethod
    async def generate_response(
        self,
        prompt: str,
        business_context: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """
        Returns a dictionary with:
        {
            "answer": str,
            "recommendations": List[str],
            "actions": List[Dict[str, str]],
            "confidence": float,
            "provider": str
        }
        """
        pass

    @abstractmethod
    async def generate_promotion_copy(
        self,
        business_name: str,
        category: str,
        channel: str,
        objective: str,
        festival: Optional[str] = None,
        discount_pct: Optional[float] = None
    ) -> Dict[str, Any]:
        pass
