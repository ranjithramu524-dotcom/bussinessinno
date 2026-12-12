from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.inventory import Inventory
from app.schemas.inventory import InventoryCreate, InventoryUpdate, InventoryResponse

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.get("", response_model=List[InventoryResponse])
def list_inventory(business_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(Inventory)
    if business_id:
        q = q.filter(Inventory.business_id == business_id)
    items = q.all()
    
    # Calculate is_low_stock dynamically
    res = []
    for it in items:
        resp = InventoryResponse.model_validate(it)
        resp.is_low_stock = it.current_quantity <= it.min_threshold
        res.append(resp)
    return res

@router.post("", response_model=InventoryResponse)
def add_inventory_item(data: InventoryCreate, db: Session = Depends(get_db)):
    it = Inventory(
        business_id=data.business_id,
        item_name=data.item_name,
        category=data.category or "Raw Materials",
        current_quantity=data.current_quantity,
        unit=data.unit or "kg",
        min_threshold=data.min_threshold or 10.0,
        reorder_quantity=data.reorder_quantity or 50.0,
        unit_cost=data.unit_cost or 0.0,
        selling_price=data.selling_price or 0.0,
        supplier_name=data.supplier_name,
        batch_number=data.batch_number,
        expiry_date=data.expiry_date
    )
    if it.current_quantity <= it.min_threshold:
        it.demand_status = "CRITICAL_LOW"
        it.ai_recommendation = f"Stock level is below threshold ({it.current_quantity} {it.unit}). Reorder immediately."
    db.add(it)
    db.commit()
    db.refresh(it)
    resp = InventoryResponse.model_validate(it)
    resp.is_low_stock = it.current_quantity <= it.min_threshold
    return resp

@router.put("/{id}", response_model=InventoryResponse)
def update_inventory_item(id: int, data: InventoryUpdate, db: Session = Depends(get_db)):
    it = db.query(Inventory).filter(Inventory.id == id).first()
    if not it:
        raise HTTPException(status_code=404, detail="Item not found")

    if data.current_quantity is not None:
        it.current_quantity = data.current_quantity
    if data.min_threshold is not None:
        it.min_threshold = data.min_threshold
    if data.unit_cost is not None:
        it.unit_cost = data.unit_cost
    if data.selling_price is not None:
        it.selling_price = data.selling_price
    if data.demand_status is not None:
        it.demand_status = data.demand_status
    if data.ai_recommendation is not None:
        it.ai_recommendation = data.ai_recommendation

    db.commit()
    db.refresh(it)
    resp = InventoryResponse.model_validate(it)
    resp.is_low_stock = it.current_quantity <= it.min_threshold
    return resp

@router.delete("/{id}")
def delete_inventory_item(id: int, db: Session = Depends(get_db)):
    it = db.query(Inventory).filter(Inventory.id == id).first()
    if not it:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(it)
    db.commit()
    return {"message": "Inventory item deleted"}
