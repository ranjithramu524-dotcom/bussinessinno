from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.procurement import Cluster, BulkOrder, BulkOrderMember
from app.models.user import User
from app.schemas.procurement import (
    ClusterResponse, BulkOrderResponse, BulkOrderMemberResponse, BulkOrderJoinRequest
)
from app.dependencies import get_current_user

router = APIRouter(prefix="/procurement", tags=["Procurement Clusters"])

@router.get("/clusters", response_model=List[ClusterResponse])
def list_clusters(db: Session = Depends(get_db)):
    return db.query(Cluster).all()

@router.get("/bulk-orders", response_model=List[BulkOrderResponse])
def list_bulk_orders(cluster_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(BulkOrder)
    if cluster_id:
        q = q.filter(BulkOrder.cluster_id == cluster_id)
    orders = q.all()

    res = []
    for b in orders:
        progress = (b.current_quantity / b.target_quantity * 100) if b.target_quantity > 0 else 0
        savings_unit = b.standard_price - b.bulk_price
        total_savings = savings_unit * b.current_quantity
        
        # serialize members
        mem_list = []
        for m in b.members:
            mem_list.append(BulkOrderMemberResponse(
                id=m.id,
                bulk_order_id=m.bulk_order_id,
                entrepreneur_id=m.entrepreneur_id,
                pledged_quantity=m.pledged_quantity,
                estimated_savings=m.estimated_savings,
                status=m.status,
                joined_at=m.joined_at,
                entrepreneur_name=m.entrepreneur.user.full_name if m.entrepreneur and m.entrepreneur.user else "Rural Entrepreneur",
                village=m.entrepreneur.village if m.entrepreneur else "Local Village"
            ))

        res.append(BulkOrderResponse(
            id=b.id,
            cluster_id=b.cluster_id,
            supplier_id=b.supplier_id,
            title=b.title,
            category=b.category,
            standard_price=b.standard_price,
            bulk_price=b.bulk_price,
            unit=b.unit,
            target_quantity=b.target_quantity,
            current_quantity=b.current_quantity,
            progress_percentage=min(100.0, round(progress, 1)),
            savings_per_unit=round(savings_unit, 2),
            total_estimated_savings=round(total_savings, 2),
            deadline=b.deadline,
            status=b.status,
            description=b.description,
            members=mem_list
        ))
    return res

@router.post("/join", response_model=BulkOrderMemberResponse)
def join_bulk_order(
    data: BulkOrderJoinRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    ent = current_user.entrepreneur_profile
    if not ent:
        raise HTTPException(status_code=400, detail="Only registered entrepreneurs can join procurement clusters")

    bulk = db.query(BulkOrder).filter(BulkOrder.id == data.bulk_order_id).first()
    if not bulk:
        raise HTTPException(status_code=404, detail="Bulk order not found")

    unit_savings = bulk.standard_price - bulk.bulk_price
    est_savings = unit_savings * data.pledged_quantity

    # Check if already joined
    existing = db.query(BulkOrderMember).filter(
        BulkOrderMember.bulk_order_id == bulk.id,
        BulkOrderMember.entrepreneur_id == ent.id
    ).first()

    if existing:
        existing.pledged_quantity += data.pledged_quantity
        existing.estimated_savings += est_savings
        mem = existing
    else:
        mem = BulkOrderMember(
            bulk_order_id=bulk.id,
            entrepreneur_id=ent.id,
            pledged_quantity=data.pledged_quantity,
            estimated_savings=est_savings,
            status="PLEDGED"
        )
        db.add(mem)

    # Update bulk order current quantity
    bulk.current_quantity += data.pledged_quantity
    db.commit()
    db.refresh(mem)

    return BulkOrderMemberResponse(
        id=mem.id,
        bulk_order_id=mem.bulk_order_id,
        entrepreneur_id=mem.entrepreneur_id,
        pledged_quantity=mem.pledged_quantity,
        estimated_savings=mem.estimated_savings,
        status=mem.status,
        joined_at=mem.joined_at,
        entrepreneur_name=current_user.full_name,
        village=ent.village
    )
