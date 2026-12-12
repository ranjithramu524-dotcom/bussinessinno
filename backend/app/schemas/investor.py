from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel
from app.schemas.business import BusinessResponse

class InvestorResponse(BaseModel):
    id: int
    user_id: int
    organization_name: Optional[str] = None
    investor_type: str
    investment_budget: float
    preferred_categories: str
    preferred_states: str
    min_expected_roi: float
    active_deals_count: int

    class Config:
        from_attributes = True

class BusinessInvestorMatchResponse(BaseModel):
    id: int
    business_id: int
    investor_id: int
    match_percentage: float
    status: str
    match_reason: str
    proposed_funding: Optional[float] = None
    created_at: datetime
    business: Optional[BusinessResponse] = None

    class Config:
        from_attributes = True

class DealProposalRequest(BaseModel):
    business_id: int
    proposed_funding: float
    equity_royalty_note: str
    message: str

class AdminAnalyticsResponse(BaseModel):
    total_users: int
    total_entrepreneurs: int
    total_investors: int
    total_businesses: int
    total_transactions: int
    total_business_volume: float
    active_schemes: int
    total_ai_requests: int
    active_procurement_clusters: int
    system_status: str
