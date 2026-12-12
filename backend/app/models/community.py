from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base

class SHGGroup(Base):
    """
    Self Help Group (SHG) / Rural Cooperative Model
    """
    __tablename__ = "shg_groups"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    village = Column(String(255), nullable=False)
    district = Column(String(255), nullable=False)
    state = Column(String(255), nullable=False)
    bank_linked = Column(Boolean, default=True)
    bank_name = Column(String(255), default="State Bank of India (Rural Branch)")
    corpus_fund = Column(Float, default=250000.0)
    monthly_contribution = Column(Float, default=500.0)
    total_loans_disbursed = Column(Float, default=180000.0)
    repayment_rate = Column(Float, default=98.5) # Percentage
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    members = relationship("SHGMember", back_populates="group", cascade="all, delete-orphan")

class SHGMember(Base):
    __tablename__ = "shg_members"

    id = Column(Integer, primary_key=True, index=True)
    group_id = Column(Integer, ForeignKey("shg_groups.id", ondelete="CASCADE"), nullable=False)
    entrepreneur_id = Column(Integer, ForeignKey("entrepreneurs.id", ondelete="CASCADE"), nullable=False)
    
    role_in_group = Column(String(50), default="Member") # President, Secretary, Treasurer, Member
    monthly_savings_paid = Column(Float, default=6000.0)
    active_loan_amount = Column(Float, default=0.0)
    status = Column(String(50), default="ACTIVE")
    joined_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    group = relationship("SHGGroup", back_populates="members")
    entrepreneur = relationship("Entrepreneur", back_populates="shg_memberships")
