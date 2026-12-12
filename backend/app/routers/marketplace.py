from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.marketplace import Supplier, Product, Order
from app.models.business import Business
from app.schemas.marketplace import (
    SupplierResponse, ProductResponse, OrderCreate, OrderResponse
)

router = APIRouter(prefix="/marketplace", tags=["Marketplace"])

@router.get("/suppliers", response_model=List[SupplierResponse])
def list_suppliers(category: Optional[str] = None, state: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(Supplier)
    if category:
        q = q.filter(Supplier.category == category)
    if state:
        q = q.filter(Supplier.state == state)
    return q.all()

@router.get("/products", response_model=List[ProductResponse])
def list_products(category: Optional[str] = None, search: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(Product).filter(Product.is_active == True)
    if category and category.lower() != "all":
        q = q.filter(Product.category == category)
    if search:
        q = q.filter(Product.title.ilike(f"%{search}%"))
    return q.all()

@router.get("/products/{id}", response_model=ProductResponse)
def get_product(id: int, db: Session = Depends(get_db)):
    p = db.query(Product).filter(Product.id == id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    return p

@router.post("/orders", response_model=OrderResponse)
def place_order(data: OrderCreate, db: Session = Depends(get_db)):
    prod = db.query(Product).filter(Product.id == data.product_id).first()
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")

    total = prod.price * data.quantity
    order = Order(
        buyer_business_id=data.buyer_business_id,
        product_id=data.product_id,
        quantity=data.quantity,
        unit_price=prod.price,
        total_amount=total,
        status="CONFIRMED",
        delivery_address=data.delivery_address or "Main Village Center, Panchayat Road",
        delivery_notes=data.delivery_notes
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

@router.get("/orders", response_model=List[OrderResponse])
def list_orders(business_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(Order)
    if business_id:
        q = q.filter(Order.buyer_business_id == business_id)
    return q.order_by(Order.id.desc()).all()
