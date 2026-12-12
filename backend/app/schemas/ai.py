from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel

class AIChatRequest(BaseModel):
    message: str
    business_id: Optional[int] = None
    conversation_id: Optional[str] = "default_session"

class AIChatResponse(BaseModel):
    answer: str
    recommendations: List[str] = []
    actions: List[Dict[str, str]] = []
    confidence: float = 0.95
    provider: str = "MockAIProvider"
    conversation_id: str
    created_at: datetime = datetime.utcnow()

class AIReportResponse(BaseModel):
    id: int
    business_id: int
    title: str
    report_type: str
    summary: str
    insights: Optional[List[str]] = []
    recommendations: Optional[List[str]] = []
    created_at: datetime

class AIAuditLogResponse(BaseModel):
    id: int
    user_id: Optional[int] = None
    action_type: str
    provider: str
    prompt_summary: str
    response_summary: str
    confidence: float
    flagged: bool
    flag_reason: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class AIPromotionRequest(BaseModel):
    business_id: int
    channel: str = "WHATSAPP" # WHATSAPP, INSTAGRAM, POSTER, SMS
    objective: str = "Promote fresh organic harvest discount"
    festival: Optional[str] = None
    discount_pct: Optional[float] = 15.0

class AIPromotionResponse(BaseModel):
    channel: str
    content: str
    hashtags: Optional[List[str]] = []
    call_to_action: str
