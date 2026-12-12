import enum
from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey, Float, Text, Enum
from sqlalchemy.orm import relationship
from app.database import Base

class TransactionType(str, enum.Enum):
    REVENUE = "REVENUE"
    EXPENSE = "EXPENSE"

class PaymentMode(str, enum.Enum):
    UPI = "UPI"
    CASH = "CASH"
    BANK_TRANSFER = "BANK_TRANSFER"
    CREDIT = "CREDIT"
    CHEQUE = "CHEQUE"

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False, index=True)
    type = Column(Enum(TransactionType), nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String(100), nullable=False, index=True)
    description = Column(String(255), nullable=True)
    payment_mode = Column(Enum(PaymentMode), default=PaymentMode.UPI)
    transaction_date = Column(Date, default=date.today)
    reference_id = Column(String(100), nullable=True)
    counterparty = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="transactions")

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False, index=True)
    category = Column(String(100), nullable=False) # Seeds, Feed, Labor, Fuel, Equipment, Packaging, Logistics
    amount = Column(Float, nullable=False)
    vendor_name = Column(String(255), nullable=True)
    notes = Column(Text, nullable=True)
    date = Column(Date, default=date.today)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="expenses")

class Revenue(Base):
    __tablename__ = "revenues"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id", ondelete="CASCADE"), nullable=False, index=True)
    source = Column(String(100), nullable=False) # Mandi Wholesale, Direct Retail, Milk Cooperative, Exports, SHG Market
    amount = Column(Float, nullable=False)
    buyer_name = Column(String(255), nullable=True)
    quantity_sold = Column(Float, nullable=True)
    unit = Column(String(50), nullable=True)
    date = Column(Date, default=date.today)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="revenues")
