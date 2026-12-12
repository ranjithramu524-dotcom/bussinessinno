from typing import Optional, List, Dict
from datetime import date, datetime
from pydantic import BaseModel
from app.models.finance import TransactionType, PaymentMode

class TransactionCreate(BaseModel):
    business_id: int
    type: TransactionType
    amount: float
    category: str
    description: Optional[str] = None
    payment_mode: Optional[PaymentMode] = PaymentMode.UPI
    transaction_date: Optional[date] = None
    reference_id: Optional[str] = None
    counterparty: Optional[str] = None

class TransactionUpdate(BaseModel):
    amount: Optional[float] = None
    category: Optional[str] = None
    description: Optional[str] = None
    payment_mode: Optional[PaymentMode] = None
    transaction_date: Optional[date] = None

class TransactionResponse(BaseModel):
    id: int
    business_id: int
    type: TransactionType
    amount: float
    category: str
    description: Optional[str] = None
    payment_mode: PaymentMode
    transaction_date: date
    reference_id: Optional[str] = None
    counterparty: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class FinancialSummaryResponse(BaseModel):
    total_revenue: float
    total_expenses: float
    net_profit: float
    profit_margin_pct: float
    revenue_growth_pct: float
    active_period: str
    category_breakdown: Dict[str, float]
    monthly_trends: List[Dict[str, float]]
