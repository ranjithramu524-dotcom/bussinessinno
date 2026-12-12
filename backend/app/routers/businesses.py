from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.business import Business, Location
from app.models.user import User
from app.schemas.business import BusinessResponse, BusinessCreate, BusinessUpdate, HealthScoreResponse
from app.dependencies import get_current_user

router = APIRouter(prefix="/businesses", tags=["Businesses"])

@router.get("", response_model=List[BusinessResponse])
def list_businesses(category: Optional[str] = None, state: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Business)
    if category:
        query = query.filter(Business.category == category)
    if state:
        query = query.join(Location).filter(Location.state == state)
    return query.all()

@router.get("/{id}", response_model=BusinessResponse)
def get_business(id: int, db: Session = Depends(get_db)):
    b = db.query(Business).filter(Business.id == id).first()
    if not b:
        raise HTTPException(status_code=404, detail="Business not found")
    return b

@router.get("/{id}/health-score", response_model=HealthScoreResponse)
def get_health_score(id: int, db: Session = Depends(get_db)):
    b = db.query(Business).filter(Business.id == id).first()
    if not b:
        raise HTTPException(status_code=404, detail="Business not found")
    
    return HealthScoreResponse(
        overall_score=b.health_score or 87.0,
        financial_health=b.financial_score or 88.0,
        inventory_health=b.inventory_score or 82.0,
        customer_growth=85.0,
        market_demand=b.market_demand_score or 90.0,
        operational_efficiency=b.operational_score or 84.0,
        funding_readiness=b.funding_readiness_score or 80.0,
        recommendations=[
            "Optimize raw material inventory to prevent 3-day stockout risk",
            "Leverage PMFME subsidy scheme to expand local processing unit",
            "Engage in joint procurement cluster to cut input freight costs by 18%"
        ]
    )

@router.post("", response_model=BusinessResponse)
def create_business(data: BusinessCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ent = current_user.entrepreneur_profile
    if not ent:
        raise HTTPException(status_code=400, detail="Only entrepreneurs can create a business")

    loc = Location(
        village=data.village,
        district=data.district,
        state=data.state,
        latitude=data.latitude or 10.7867,
        longitude=data.longitude or 79.1378
    )
    db.add(loc)
    db.commit()
    db.refresh(loc)

    biz = Business(
        entrepreneur_id=ent.id,
        location_id=loc.id,
        name=data.name,
        category=data.category,
        stage=data.stage or "Growth",
        description=data.description,
        established_year=data.established_year or 2022,
        employee_count=data.employee_count or 3,
        funding_required=data.funding_required or 250000.0,
        health_score=86.0
    )
    db.add(biz)
    db.commit()
    db.refresh(biz)
    return biz
