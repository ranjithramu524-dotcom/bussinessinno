from typing import Optional
from datetime import date, datetime
from pydantic import BaseModel

class InventoryCreate(BaseModel):
    business_id: int
    item_name: str
    category: Optional[str] = "Raw Materials"
    current_quantity: float
    unit: Optional[str] = "kg"
    min_threshold: Optional[float] = 10.0
    reorder_quantity: Optional[float] = 50.0
    unit_cost: Optional[float] = 0.0
    selling_price: Optional[float] = 0.0
    supplier_name: Optional[str] = None
    batch_number: Optional[str] = None
    expiry_date: Optional[date] = None

class InventoryUpdate(BaseModel):
    current_quantity: Optional[float] = None
    min_threshold: Optional[float] = None
    unit_cost: Optional[float] = None
    selling_price: Optional[float] = None
    demand_status: Optional[str] = None
    ai_recommendation: Optional[str] = None

class InventoryResponse(BaseModel):
    id: int
    business_id: int
    item_name: str
    category: str
    current_quantity: float
    unit: str
    min_threshold: float
    reorder_quantity: float
    unit_cost: float
    selling_price: float
    supplier_name: Optional[str] = None
    batch_number: Optional[str] = None
    expiry_date: Optional[date] = None
    demand_status: str
    ai_recommendation: Optional[str] = None
    is_low_stock: bool = False
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
