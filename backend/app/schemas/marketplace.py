from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

class SupplierResponse(BaseModel):
    id: int
    name: str
    contact_person: Optional[str] = None
    phone: Optional[str] = None
    category: str
    village: str
    state: str
    rating: float
    is_verified: bool
    description: Optional[str] = None

    class Config:
        from_attributes = True

class ProductResponse(BaseModel):
    id: int
    supplier_id: int
    title: str
    category: str
    description: Optional[str] = None
    price: float
    unit: str
    available_stock: float
    rating: float
    image_url: Optional[str] = None
    delivery_time_days: int
    is_active: bool
    supplier: Optional[SupplierResponse] = None

    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    buyer_business_id: int
    product_id: int
    quantity: float
    delivery_address: Optional[str] = None
    delivery_notes: Optional[str] = None

class OrderResponse(BaseModel):
    id: int
    buyer_business_id: int
    product_id: int
    quantity: float
    unit_price: float
    total_amount: float
    status: str
    delivery_address: Optional[str] = None
    created_at: datetime
    product: Optional[ProductResponse] = None

    class Config:
        from_attributes = True
