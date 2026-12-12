import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum, Text, Float
from sqlalchemy.orm import relationship
from app.database import Base

class RoleEnum(str, enum.Enum):
    ENTREPRENEUR = "ENTREPRENEUR"
    INVESTOR = "INVESTOR"
    ADMIN = "ADMIN"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    phone = Column(String(50), nullable=True)
    role = Column(Enum(RoleEnum), default=RoleEnum.ENTREPRENEUR, nullable=False)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    avatar_url = Column(String(500), nullable=True)
    preferred_language = Column(String(20), default="en")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    entrepreneur_profile = relationship("Entrepreneur", back_populates="user", uselist=False, cascade="all, delete-orphan")
    investor_profile = relationship("Investor", back_populates="user", uselist=False, cascade="all, delete-orphan")
    notifications = relationship("Notification", back_populates="user", cascade="all, delete-orphan")
    ai_consultations = relationship("AIConsultation", back_populates="user")
    audit_logs = relationship("AuditLog", back_populates="user")

class Entrepreneur(Base):
    __tablename__ = "entrepreneurs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    village = Column(String(255), nullable=False)
    district = Column(String(255), nullable=False)
    state = Column(String(255), nullable=False)
    pincode = Column(String(20), nullable=True)
    aadhaar_verified = Column(Boolean, default=False)
    education = Column(String(255), nullable=True)
    years_in_business = Column(Integer, default=1)
    primary_category = Column(String(100), default="Agriculture")
    bio = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="entrepreneur_profile")
    businesses = relationship("Business", back_populates="entrepreneur", cascade="all, delete-orphan")
    trust_scores = relationship("TrustScore", back_populates="entrepreneur", cascade="all, delete-orphan")
    shg_memberships = relationship("SHGMember", back_populates="entrepreneur", cascade="all, delete-orphan")
    bulk_order_participations = relationship("BulkOrderMember", back_populates="entrepreneur")

class Investor(Base):
    __tablename__ = "investors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    organization_name = Column(String(255), nullable=True)
    investor_type = Column(String(100), default="Angel / Impact Fund")  # Angel, Impact Fund, Rural Development Fund, Bank
    investment_budget = Column(Float, default=1000000.0) # INR
    preferred_categories = Column(String(500), default="Agriculture, Dairy, Food Processing")
    preferred_states = Column(String(500), default="Tamil Nadu, Karnataka, Andhra Pradesh")
    min_expected_roi = Column(Float, default=12.0) # Percentage
    active_deals_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="investor_profile")
    matches = relationship("BusinessInvestorMatch", back_populates="investor", cascade="all, delete-orphan")
