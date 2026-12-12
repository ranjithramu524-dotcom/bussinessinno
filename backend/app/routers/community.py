from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.community import SHGGroup, SHGMember
from app.models.user import User
from app.dependencies import get_current_user
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/community", tags=["SHG & Cooperatives"])

class SHGMemberResponse(BaseModel):
    id: int
    role_in_group: str
    monthly_savings_paid: float
    active_loan_amount: float
    status: str
    joined_at: datetime
    entrepreneur_name: str
    village: str

class SHGGroupResponse(BaseModel):
    id: int
    name: str
    village: str
    district: str
    state: str
    bank_linked: bool
    bank_name: str
    corpus_fund: float
    monthly_contribution: float
    total_loans_disbursed: float
    repayment_rate: float
    description: str
    members_count: int
    members: List[SHGMemberResponse] = []

@router.get("/shg-groups", response_model=List[SHGGroupResponse])
def list_shg_groups(db: Session = Depends(get_db)):
    groups = db.query(SHGGroup).all()
    results = []
    for g in groups:
        m_list = []
        for m in g.members:
            m_list.append(SHGMemberResponse(
                id=m.id,
                role_in_group=m.role_in_group,
                monthly_savings_paid=m.monthly_savings_paid,
                active_loan_amount=m.active_loan_amount,
                status=m.status,
                joined_at=m.joined_at,
                entrepreneur_name=m.entrepreneur.user.full_name if m.entrepreneur and m.entrepreneur.user else "SHG Member",
                village=m.entrepreneur.village if m.entrepreneur else g.village
            ))
        results.append(SHGGroupResponse(
            id=g.id,
            name=g.name,
            village=g.village,
            district=g.district,
            state=g.state,
            bank_linked=g.bank_linked,
            bank_name=g.bank_name,
            corpus_fund=g.corpus_fund,
            monthly_contribution=g.monthly_contribution,
            total_loans_disbursed=g.total_loans_disbursed,
            repayment_rate=g.repayment_rate,
            description=g.description or "",
            members_count=len(g.members),
            members=m_list
        ))
    return results
