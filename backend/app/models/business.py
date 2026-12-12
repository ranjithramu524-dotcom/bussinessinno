from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    village = Column(String(255), nullable=False)
    district = Column(String(255), nullable=False)
    state = Column(String(255), nullable=False)
    pincode = Column(String(20), nullable=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    address_line = Column(String(500), nullable=True)

    # Relationships
    businesses = relationship("Business", back_populates="location")
    suppliers = relationship("Supplier", back_populates="location")

class Business(Base):
    __tablename__ = "businesses"

    id = Column(Integer, primary_key=True, index=True)
    entrepreneur_id = Column(Integer, ForeignKey("entrepreneurs.id", ondelete="CASCADE"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id", ondelete="SET NULL"), nullable=True)
    
    name = Column(String(255), nullable=False, index=True)
    category = Column(String(100), nullable=False, index=True) # Agriculture, Dairy, Handicrafts, etc.
    stage = Column(String(50), default="Growth") # Early, Growth, Scaling, Mature
    description = Column(Text, nullable=True)
    established_year = Column(Integer, default=2021)
    employee_count = Column(Integer, default=3)
    
    # Financial metrics
    annual_revenue = Column(Float, default=450000.0)
    monthly_revenue = Column(Float, default=38000.0)
    monthly_expenses = Column(Float, default=22000.0)
    funding_required = Column(Float, default=250000.0)
    
    # Health & Trust Scores (0-100)
    health_score = Column(Float, default=85.0)
    financial_score = Column(Float, default=88.0)
    inventory_score = Column(Float, default=82.0)
    market_demand_score = Column(Float, default=90.0)
    operational_score = Column(Float, default=84.0)
    funding_readiness_score = Column(Float, default=80.0)
    trust_score = Column(Float, default=88.0)

    is_verified = Column(Boolean, default=True)
    verification_status = Column(String(50), default="VERIFIED") # PENDING, VERIFIED, REJECTED
    image_url = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    entrepreneur = relationship("Entrepreneur", back_populates="businesses")
    location = relationship("Location", back_populates="businesses")
    transactions = relationship("Transaction", back_populates="business", cascade="all, delete-orphan")
    expenses = relationship("Expense", back_populates="business", cascade="all, delete-orphan")
    revenues = relationship("Revenue", back_populates="business", cascade="all, delete-orphan")
    inventory_items = relationship("Inventory", back_populates="business", cascade="all, delete-orphan")
    scheme_matches = relationship("SchemeMatch", back_populates="business", cascade="all, delete-orphan")
    ai_consultations = relationship("AIConsultation", back_populates="business", cascade="all, delete-orphan")
    ai_reports = relationship("AIReport", back_populates="business", cascade="all, delete-orphan")
    investor_matches = relationship("BusinessInvestorMatch", back_populates="business", cascade="all, delete-orphan")
    ratings = relationship("Rating", back_populates="business", cascade="all, delete-orphan")

class TrustScore(Base):
    __tablename__ = "trust_scores"

    id = Column(Integer, primary_key=True, index=True)
    entrepreneur_id = Column(Integer, ForeignKey("entrepreneurs.id", ondelete="CASCADE"), nullable=False)
    overall_score = Column(Float, default=85.0)
    activity_score = Column(Float, default=88.0)
    transaction_consistency = Column(Float, default=90.0)
    repayment_history = Column(Float, default=85.0)
    peer_feedback = Column(Float, default=82.0)
    identity_verification = Column(Float, default=100.0)
    explanation = Column(Text, nullable=True)
    calculated_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    entrepreneur = relationship("Entrepreneur", back_populates="trust_scores")

class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False)
    reviewer_name = Column(String(255), nullable=False)
    reviewer_role = Column(String(100), default="Customer") # Customer, Supplier, Peer, Investor
    score = Column(Float, default=5.0)
    comment = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="ratings")

class BusinessInvestorMatch(Base):
    __tablename__ = "business_investor_matches"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False)
    investor_id = Column(Integer, ForeignKey("investors.id", ondelete="CASCADE"), nullable=False)
    match_percentage = Column(Float, default=90.0)
    status = Column(String(50), default="MATCHED") # MATCHED, PROPOSED, CONNECTED, FUNDED, DECLINED
    match_reason = Column(Text, nullable=False)
    proposed_funding = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="investor_matches")
    investor = relationship("Investor", back_populates="matches")
