import enum
from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey, Float, Text, Enum
from sqlalchemy.orm import relationship
from app.database import Base

class NotificationType(str, enum.Enum):
    INVENTORY = "INVENTORY"
    INVESTOR_MATCH = "INVESTOR_MATCH"
    SCHEME_OPPORTUNITY = "SCHEME_OPPORTUNITY"
    PROCUREMENT_DISCOUNT = "PROCUREMENT_DISCOUNT"
    WEATHER_WARNING = "WEATHER_WARNING"
    PAYMENT_RECEIVED = "PAYMENT_RECEIVED"
    NEW_ORDER = "NEW_ORDER"
    SYSTEM = "SYSTEM"

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    title = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    type = Column(Enum(NotificationType), default=NotificationType.SYSTEM)
    is_read = Column(Boolean, default=False)
    action_url = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="notifications")

class Dispute(Base):
    __tablename__ = "disputes"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id", ondelete="SET NULL"), nullable=True)
    complainant_name = Column(String(255), nullable=False)
    respondent_name = Column(String(255), nullable=False)
    reason = Column(String(255), nullable=False)
    details = Column(Text, nullable=False)
    status = Column(String(50), default="OPEN") # OPEN, MEDIATING, RESOLVED, CLOSED
    resolution_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class WeatherAlert(Base):
    __tablename__ = "weather_alerts"

    id = Column(Integer, primary_key=True, index=True)
    region = Column(String(255), nullable=False) # e.g. Madurai, Wayanad, Belagavi
    alert_type = Column(String(100), nullable=False) # Heavy Rainfall, Frost Warning, Heatwave, Pest Risk
    severity = Column(String(50), default="MEDIUM")  # LOW, MEDIUM, HIGH, SEVERE
    message = Column(Text, nullable=False)
    advisory = Column(Text, nullable=False)
    effective_from = Column(Date, default=date.today)
    effective_until = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Festival(Base):
    __tablename__ = "festivals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False) # Pongal, Diwali, Onam, Ugadi, Ganesh Chaturthi
    state = Column(String(100), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    high_demand_categories = Column(String(255), default="Sweets, Flowers, Dairy, Textiles, Handicrafts")
    sales_multiplier_expected = Column(Float, default=1.8) # 1.8x average sales

class Promotion(Base):
    __tablename__ = "promotions"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False)
    campaign_title = Column(String(255), nullable=False)
    channel = Column(String(50), default="WHATSAPP") # WHATSAPP, INSTAGRAM, POSTER, SMS
    content = Column(Text, nullable=False)
    target_audience = Column(String(255), default="Local Village & Nearby Mandi Customers")
    festival_tag = Column(String(100), nullable=True)
    clicks_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
