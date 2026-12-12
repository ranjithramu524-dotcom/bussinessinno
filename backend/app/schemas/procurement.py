from typing import Optional, List
from datetime import date, datetime
from pydantic import BaseModel

class ClusterResponse(BaseModel):
    id: int
    name: str
    region: str
    state: str
    focus_category: str
    active_members_count: int
    total_savings_generated: float

    class Config:
        from_attributes = True

class BulkOrderMemberResponse(BaseModel):
    id: int
    bulk_order_id: int
    entrepreneur_id: int
    pledged_quantity: float
    estimated_savings: float
    status: str
    joined_at: datetime
    entrepreneur_name: Optional[str] = None
    village: Optional[str] = None

    class Config:
        from_attributes = True

class BulkOrderResponse(BaseModel):
    id: int
    cluster_id: Optional[int] = None
    supplier_id: Optional[int] = None
    title: str
    category: str
    standard_price: float
    bulk_price: float
    unit: str
    target_quantity: float
    current_quantity: float
    progress_percentage: float = 0.0
    savings_per_unit: float = 0.0
    total_estimated_savings: float = 0.0
    deadline: date
    status: str
    description: Optional[str] = None
    members: Optional[List[BulkOrderMemberResponse]] = None

    class Config:
        from_attributes = True

class BulkOrderJoinRequest(BaseModel):
    bulk_order_id: int
    pledged_quantity: float
