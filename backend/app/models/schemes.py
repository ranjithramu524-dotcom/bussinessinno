from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base

class GovernmentScheme(Base):
    __tablename__ = "government_schemes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    department = Column(String(255), nullable=False) # e.g. Ministry of MSME, Ministry of Agriculture, NABARD
    state = Column(String(100), default="All India", index=True) # All India, Tamil Nadu, Kerala, Karnataka, Andhra Pradesh, etc.
    category = Column(String(100), nullable=False, index=True)   # Agriculture, Dairy, Solar, Women Entrepreneurs, Food Processing
    
    subsidy_percentage = Column(Float, default=35.0)
    max_support_amount = Column(Float, default=1000000.0) # INR
    income_limit = Column(Float, nullable=True) # Max annual income limit if applicable
    eligible_business_types = Column(String(500), default="Individual, SHG, Cooperative, FPO")
    
    eligibility_criteria = Column(Text, nullable=False)
    required_documents = Column(Text, nullable=False) # Aadhaar, Land Record, Bank Passbook, Business PAN, Project Report
    application_url = Column(String(500), nullable=True)
    description = Column(Text, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    matches = relationship("SchemeMatch", back_populates="scheme", cascade="all, delete-orphan")

class SchemeMatch(Base):
    __tablename__ = "scheme_matches"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False)
    scheme_id = Column(Integer, ForeignKey("government_schemes.id", ondelete="CASCADE"), nullable=False)
    
    match_score = Column(Float, default=85.0) # 0 to 100 percentage
    why_matched = Column(Text, nullable=False)
    potential_benefit = Column(String(255), nullable=False) # e.g. "Up to 35% capital subsidy (₹8,75,000)"
    status = Column(String(50), default="RECOMMENDED")      # RECOMMENDED, APPLIED, APPROVED, DISBURSED
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="scheme_matches")
    scheme = relationship("GovernmentScheme", back_populates="matches")
