from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

class LocationResponse(BaseModel):
    id: int
    village: str
    district: str
    state: str
    pincode: Optional[str] = None
    latitude: float
    longitude: float

    class Config:
        from_attributes = True

class BusinessCreate(BaseModel):
    name: str
    category: str
    stage: Optional[str] = "Growth"
    description: Optional[str] = None
    established_year: Optional[int] = 2022
    employee_count: Optional[int] = 3
    funding_required: Optional[float] = 200000.0
    village: str
    district: str
    state: str
    latitude: Optional[float] = 10.7867
    longitude: Optional[float] = 79.1378

class BusinessUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    stage: Optional[str] = None
    description: Optional[str] = None
    employee_count: Optional[int] = None
    funding_required: Optional[float] = None

class BusinessResponse(BaseModel):
    id: int
    entrepreneur_id: int
    name: str
    category: str
    stage: str
    description: Optional[str] = None
    established_year: int
    employee_count: int
    annual_revenue: float
    monthly_revenue: float
    monthly_expenses: float
    funding_required: float
    health_score: float
    financial_score: float
    inventory_score: float
    market_demand_score: float
    operational_score: float
    funding_readiness_score: float
    trust_score: float
    is_verified: bool
    image_url: Optional[str] = None
    location: Optional[LocationResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True

class HealthScoreResponse(BaseModel):
    overall_score: float
    financial_health: float
    inventory_health: float
    customer_growth: float
    market_demand: float
    operational_efficiency: float
    funding_readiness: float
    recommendations: List[str]
