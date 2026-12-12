from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base

class AIConsultation(Base):
    __tablename__ = "ai_consultations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="SET NULL"), nullable=True)
    
    conversation_id = Column(String(100), index=True, nullable=False)
    role = Column(String(50), default="user") # user, assistant, system
    user_prompt = Column(Text, nullable=False)
    ai_response = Column(Text, nullable=False)
    
    recommendations_json = Column(Text, nullable=True) # JSON list of actionable recommendations
    actions_json = Column(Text, nullable=True)         # Suggested deep-link actions or API triggers
    confidence_score = Column(Float, default=0.95)
    provider = Column(String(50), default="Gemini-1.5-Flash") # Gemini-1.5-Flash, MockAIProvider, etc.
    is_flagged = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="ai_consultations")
    business = relationship("Business", back_populates="ai_consultations")

class AIReport(Base):
    __tablename__ = "ai_reports"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False)
    
    title = Column(String(255), nullable=False)
    report_type = Column(String(100), default="MORNING_BRIEF") # MORNING_BRIEF, EXPENSE_AUDIT, DEMAND_FORECAST, HARVEST_PROJECTION
    summary = Column(Text, nullable=False)
    insights_json = Column(Text, nullable=True)
    recommendations_json = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="ai_reports")

class AuditLog(Base):
    """
    Responsible AI Audit Center model for Admin review.
    Logs every AI transaction, provider used, confidence, safety flags, and execution latency.
    """
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    action_type = Column(String(100), nullable=False) # AI_CHAT, SCHEME_MATCH, PRICE_PREDICTION, LOAN_READINESS
    provider = Column(String(50), default="MockAIProvider")
    prompt_summary = Column(String(500), nullable=False)
    response_summary = Column(String(500), nullable=False)
    confidence = Column(Float, default=0.95)
    flagged = Column(Boolean, default=False)
    flag_reason = Column(String(255), nullable=True)
    status = Column(String(50), default="APPROVED") # APPROVED, FLAGGED, UNDER_REVIEW
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="audit_logs")
