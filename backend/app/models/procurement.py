from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Cluster(Base):
    __tablename__ = "clusters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    region = Column(String(255), nullable=False) # e.g., Thanjavur Delta, Wayanad Spices, Mandya Dairy
    state = Column(String(255), nullable=False)
    focus_category = Column(String(100), nullable=False)
    active_members_count = Column(Integer, default=15)
    total_savings_generated = Column(Float, default=150000.0)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    bulk_orders = relationship("BulkOrder", back_populates="cluster")

class BulkOrder(Base):
    """
    Procurement Clusters: 'Buy Together. Save Together.'
    Aggregates demands to negotiate lower wholesale pricing.
    """
    __tablename__ = "bulk_orders"

    id = Column(Integer, primary_key=True, index=True)
    cluster_id = Column(Integer, ForeignKey("clusters.id", ondelete="SET NULL"), nullable=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id", ondelete="SET NULL"), nullable=True)
    
    title = Column(String(255), nullable=False) # e.g. "NPK Organic Bio-Fertilizer 50kg Bags"
    category = Column(String(100), nullable=False)
    standard_price = Column(Float, nullable=False) # e.g. 1200
    bulk_price = Column(Float, nullable=False)     # e.g. 980
    unit = Column(String(50), default="bag")
    
    target_quantity = Column(Float, default=100.0)
    current_quantity = Column(Float, default=65.0)
    
    deadline = Column(Date, nullable=False)
    status = Column(String(50), default="ACTIVE") # ACTIVE, LOCKED, FULFILLED, COMPLETED
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    cluster = relationship("Cluster", back_populates="bulk_orders")
    supplier = relationship("Supplier", back_populates="bulk_orders")
    members = relationship("BulkOrderMember", back_populates="bulk_order", cascade="all, delete-orphan")

class BulkOrderMember(Base):
    __tablename__ = "bulk_order_members"

    id = Column(Integer, primary_key=True, index=True)
    bulk_order_id = Column(Integer, ForeignKey("bulk_orders.id", ondelete="CASCADE"), nullable=False)
    entrepreneur_id = Column(Integer, ForeignKey("entrepreneurs.id", ondelete="CASCADE"), nullable=False)
    
    pledged_quantity = Column(Float, nullable=False)
    estimated_savings = Column(Float, default=0.0) # (standard_price - bulk_price) * pledged_qty
    status = Column(String(50), default="PLEDGED") # PLEDGED, CONFIRMED, DELIVERED
    joined_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    bulk_order = relationship("BulkOrder", back_populates="members")
    entrepreneur = relationship("Entrepreneur", back_populates="bulk_order_participations")
