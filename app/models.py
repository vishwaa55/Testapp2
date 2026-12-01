"""SQLAlchemy ORM models for OrderDesk."""

from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database import Base


class Order(Base):
    """Represents a customer order in OrderDesk."""

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(120), nullable=False)
    customer_email = Column(String(200), nullable=False)
    status = Column(String(32), nullable=False, default="pending", index=True)
    subtotal = Column(Float, nullable=False)
    tax_rate = Column(Float, nullable=False, default=0.0)
    coupon_discount_pct = Column(Float, nullable=False, default=0.0)
    discount_amount = Column(Float, nullable=False, default=0.0)
    tax_amount = Column(Float, nullable=False, default=0.0)
    total_amount = Column(Float, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
