from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.schemes import GovernmentScheme, SchemeMatch
from app.models.business import Business
from app.schemas.schemes import (
    GovernmentSchemeResponse, SchemeMatchResponse, SchemeMatchRequest
)
from app.services.scheme_service import evaluate_and_rank_schemes

router = APIRouter(prefix="/schemes", tags=["Government Schemes"])

@router.get("", response_model=List[GovernmentSchemeResponse])
def list_schemes(category: Optional[str] = None, state: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(GovernmentScheme).filter(GovernmentScheme.is_active == True)
    if category and category.lower() != "all":
        q = q.filter(GovernmentScheme.category.ilike(f"%{category}%"))
    if state and state.lower() != "all india":
        q = q.filter(GovernmentScheme.state.in_([state, "All India"]))
    return q.all()

@router.get("/{id}", response_model=GovernmentSchemeResponse)
def get_scheme(id: int, db: Session = Depends(get_db)):
    s = db.query(GovernmentScheme).filter(GovernmentScheme.id == id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Scheme not found")
    return s

@router.post("/match", response_model=List[SchemeMatchResponse])
def match_schemes(data: SchemeMatchRequest, db: Session = Depends(get_db)):
    biz = db.query(Business).filter(Business.id == data.business_id).first()
    if not biz:
        raise HTTPException(status_code=404, detail="Business not found")

    ranked = evaluate_and_rank_schemes(db, biz)
    results = []

    for item in ranked:
        s = item["scheme"]
        results.append(SchemeMatchResponse(
            id=s.id,
            business_id=biz.id,
            scheme_id=s.id,
            match_score=item["match_score"],
            why_matched=item["why_matched"],
            potential_benefit=item["potential_benefit"],
            status="RECOMMENDED",
            created_at=biz.created_at,
            scheme=GovernmentSchemeResponse.model_validate(s)
        ))

    return results
