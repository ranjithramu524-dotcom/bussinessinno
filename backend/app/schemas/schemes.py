from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

class GovernmentSchemeResponse(BaseModel):
    id: int
    name: str
    department: str
    state: str
    category: str
    subsidy_percentage: float
    max_support_amount: float
    income_limit: Optional[float] = None
    eligible_business_types: str
    eligibility_criteria: str
    required_documents: str
    application_url: Optional[str] = None
    description: str
    is_active: bool

    class Config:
        from_attributes = True

class SchemeMatchResponse(BaseModel):
    id: int
    business_id: int
    scheme_id: int
    match_score: float
    why_matched: str
    potential_benefit: str
    status: str
    created_at: datetime
    scheme: Optional[GovernmentSchemeResponse] = None

    class Config:
        from_attributes = True

class SchemeMatchRequest(BaseModel):
    business_id: int
    category: Optional[str] = None
    state: Optional[str] = None
    annual_revenue: Optional[float] = None
