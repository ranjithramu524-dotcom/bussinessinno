import json
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.ai import AIConsultation, AIReport, AuditLog
from app.models.business import Business
from app.models.inventory import Inventory
from app.models.user import User
from app.schemas.ai import (
    AIChatRequest, AIChatResponse, AIReportResponse,
    AIPromotionRequest, AIPromotionResponse
)
from app.services.ai import get_ai_provider, get_ai_mode_status
from app.dependencies import get_current_user

router = APIRouter(prefix="/ai", tags=["AI Copilot"])

@router.get("/status")
def ai_status():
    return get_ai_mode_status()

@router.post("/chat", response_model=AIChatResponse)
async def ai_chat(
    data: AIChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    business_context = {}
    biz = None
    if data.business_id:
        biz = db.query(Business).filter(Business.id == data.business_id).first()
    elif current_user.entrepreneur_profile and current_user.entrepreneur_profile.businesses:
        biz = current_user.entrepreneur_profile.businesses[0]

    if biz:
        # Fetch low stock items for context
        low_items = db.query(Inventory).filter(
            Inventory.business_id == biz.id,
            Inventory.current_quantity <= Inventory.min_threshold
        ).all()
        
        business_context = {
            "name": biz.name,
            "category": biz.category,
            "stage": biz.stage,
            "annual_revenue": biz.annual_revenue,
            "monthly_revenue": biz.monthly_revenue,
            "monthly_expenses": biz.monthly_expenses,
            "health_score": biz.health_score,
            "trust_score": biz.trust_score,
            "location": f"{biz.location.village}, {biz.location.state}" if biz.location else "Tamil Nadu",
            "low_stock_items": [f"{item.item_name} ({item.current_quantity} {item.unit})" for item in low_items]
        }

    provider = get_ai_provider()
    res = await provider.generate_response(
        prompt=data.message,
        business_context=business_context
    )

    # Save consultation to database
    consultation = AIConsultation(
        user_id=current_user.id,
        business_id=biz.id if biz else None,
        conversation_id=data.conversation_id or "default",
        user_prompt=data.message,
        ai_response=res["answer"],
        recommendations_json=json.dumps(res.get("recommendations", [])),
        actions_json=json.dumps(res.get("actions", [])),
        confidence_score=res.get("confidence", 0.95),
        provider=res.get("provider", "MockAIProvider")
    )
    db.add(consultation)

    # Log to Audit Log for Admin Responsible AI transparency
    audit = AuditLog(
        user_id=current_user.id,
        action_type="AI_CHAT",
        provider=res.get("provider", "MockAIProvider"),
        prompt_summary=data.message[:450],
        response_summary=res["answer"][:450],
        confidence=res.get("confidence", 0.95),
        status="APPROVED"
    )
    db.add(audit)
    db.commit()

    return AIChatResponse(
        answer=res["answer"],
        recommendations=res.get("recommendations", []),
        actions=res.get("actions", []),
        confidence=res.get("confidence", 0.95),
        provider=res.get("provider", "MockAIProvider"),
        conversation_id=data.conversation_id or "default"
    )

@router.get("/reports/{business_id}", response_model=List[AIReportResponse])
def get_ai_reports(business_id: int, db: Session = Depends(get_db)):
    reports = db.query(AIReport).filter(AIReport.business_id == business_id).all()
    out = []
    for r in reports:
        insights = json.loads(r.insights_json) if r.insights_json else []
        recs = json.loads(r.recommendations_json) if r.recommendations_json else []
        out.append(AIReportResponse(
            id=r.id,
            business_id=r.business_id,
            title=r.title,
            report_type=r.report_type,
            summary=r.summary,
            insights=insights,
            recommendations=recs,
            created_at=r.created_at
        ))
    return out

@router.post("/promotions", response_model=AIPromotionResponse)
async def generate_promotion(data: AIPromotionRequest, db: Session = Depends(get_db)):
    biz = db.query(Business).filter(Business.id == data.business_id).first()
    biz_name = biz.name if biz else "Rural Farm Direct"
    cat = biz.category if biz else "Agriculture"

    provider = get_ai_provider()
    promo = await provider.generate_promotion_copy(
        business_name=biz_name,
        category=cat,
        channel=data.channel,
        objective=data.objective,
        festival=data.festival,
        discount_pct=data.discount_pct
    )
    return AIPromotionResponse(
        channel=promo["channel"],
        content=promo["content"],
        hashtags=promo.get("hashtags", []),
        call_to_action=promo.get("call_to_action", "Order Now")
    )
