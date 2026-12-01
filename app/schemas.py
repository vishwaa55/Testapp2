"""Pydantic v2 schemas for OrderDesk API requests and responses."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, Field


class PricingPreviewRequest(BaseModel):
    """Request payload for previewing order pricing."""

    subtotal: float = Field(..., ge=0.0, description="Order subtotal before discount and tax.")
    tax_rate: float = Field(0.0, ge=0.0, le=100.0, description="Tax rate percentage (e.g. 5.0 for 5%).")
    coupon_discount_pct: float = Field(
        0.0, ge=0.0, le=100.0, description="Coupon discount percentage (e.g. 10.0 for 10%)."
    )


class PricingBreakdown(BaseModel):
    """Calculated pricing breakdown for an order."""

    subtotal: float
    coupon_discount_pct: float
    discount_amount: float
    taxable_amount: float
    tax_rate: float
    tax_amount: float
    final_total: float


class OrderCreate(BaseModel):
    """Request payload for creating a new order."""

    customer_name: str = Field(..., min_length=1, max_length=120)
    customer_email: str = Field(..., min_length=3, max_length=200)
    status: str = Field(default="pending", pattern="^(pending|processing|completed|cancelled)$")
    subtotal: float = Field(..., ge=0.0)
    tax_rate: float = Field(0.0, ge=0.0, le=100.0)
    coupon_discount_pct: float = Field(0.0, ge=0.0, le=100.0)


class OrderResponse(BaseModel):
    """Serialized representation of an order."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_name: str
    customer_email: str
    status: str
    subtotal: float
    tax_rate: float
    coupon_discount_pct: float
    discount_amount: float
    tax_amount: float
    total_amount: float
    created_at: datetime


class OrderListResponse(BaseModel):
    """Paginated list of orders."""

    items: List[OrderResponse]
    total: int
    page: int
    page_size: int


class AnalyticsSummary(BaseModel):
    """Order completion analytics summary."""

    total_orders: int
    completed_orders: int
    pending_orders: int
    cancelled_orders: int
    completion_rate: float


class ExportWriteRequest(BaseModel):
    """Request payload for writing an export file."""

    filename: str = Field(..., min_length=1, max_length=255)
    content: str


class ExportReadResponse(BaseModel):
    """Response payload for reading an exported file."""

    filename: str
    content: str
