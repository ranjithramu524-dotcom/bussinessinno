from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False, index=True)
    
    item_name = Column(String(255), nullable=False)
    category = Column(String(100), default="Raw Materials") # Raw Materials, Finished Goods, Packaging, Seeds, Feed
    current_quantity = Column(Float, default=0.0)
    unit = Column(String(50), default="kg") # kg, liters, bags, boxes, pieces, quintals
    min_threshold = Column(Float, default=10.0)
    reorder_quantity = Column(Float, default=50.0)
    
    unit_cost = Column(Float, default=0.0)
    selling_price = Column(Float, default=0.0)
    
    supplier_name = Column(String(255), nullable=True)
    batch_number = Column(String(100), nullable=True)
    expiry_date = Column(Date, nullable=True)
    
    # AI demand alert
    demand_status = Column(String(50), default="NORMAL") # HIGH, NORMAL, LOW, CRITICAL_LOW
    ai_recommendation = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="inventory_items")
