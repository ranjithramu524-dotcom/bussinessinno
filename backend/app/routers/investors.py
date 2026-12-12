from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User, Investor, RoleEnum
from app.models.business import Business, BusinessInvestorMatch, Location
from app.schemas.investor import (
    InvestorResponse, BusinessInvestorMatchResponse, DealProposalRequest
)
from app.schemas.business import BusinessResponse
from app.services.matching_service import calculate_investor_business_match
from app.dependencies import get_current_user

router = APIRouter(prefix="/investors", tags=["Investors & Matching"])

@router.get("", response_model=List[InvestorResponse])
def list_investors(db: Session = Depends(get_db)):
    return db.query(Investor).all()

@router.get("/discover", response_model=List[BusinessInvestorMatchResponse])
def discover_businesses_for_investor(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    inv = current_user.investor_profile
    if not inv:
        # fallback to first investor in database for demo browsing
        inv = db.query(Investor).first()
        if not inv:
            return []

    # Get all active businesses
    businesses = db.query(Business).filter(Business.is_verified == True).limit(20).all()
    results = []

    for b in businesses:
        match_info = calculate_investor_business_match(inv, b)
        results.append(BusinessInvestorMatchResponse(
            id=b.id,
            business_id=b.id,
            investor_id=inv.id,
            match_percentage=match_info["match_percentage"],
            status="MATCHED",
            match_reason=match_info["match_reason"],
            proposed_funding=b.funding_required,
            created_at=b.created_at,
            business=BusinessResponse.model_validate(b)
        ))

    results.sort(key=lambda x: x.match_percentage, reverse=True)
    return results

@router.post("/propose-deal")
def propose_deal(
    data: DealProposalRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    inv = current_user.investor_profile
    if not inv:
        raise HTTPException(status_code=400, detail="Only verified investors can propose deals")

    biz = db.query(Business).filter(Business.id == data.business_id).first()
    if not biz:
        raise HTTPException(status_code=404, detail="Business not found")

    # Record or update match status to PROPOSED
    match = db.query(BusinessInvestorMatch).filter(
        BusinessInvestorMatch.business_id == biz.id,
        BusinessInvestorMatch.investor_id == inv.id
    ).first()

    if not match:
        match = BusinessInvestorMatch(
            business_id=biz.id,
            investor_id=inv.id,
            match_percentage=92.0,
            status="PROPOSED",
            match_reason=f"Deal proposed: {data.equity_royalty_note}",
            proposed_funding=data.proposed_funding
        )
        db.add(match)
    else:
        match.status = "PROPOSED"
        match.proposed_funding = data.proposed_funding
        match.match_reason = f"Deal proposed: {data.equity_royalty_note}"

    db.commit()
    return {"message": "Deal proposal submitted successfully to entrepreneur", "status": "PROPOSED"}
