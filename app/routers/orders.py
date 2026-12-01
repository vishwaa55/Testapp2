"""Order management endpoints."""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    OrderCreate,
    OrderListResponse,
    OrderResponse,
    PricingBreakdown,
    PricingPreviewRequest,
)
from app.services.order_service import create_order, get_order_by_id, list_orders
from app.services.pricing_service import calculate_order_total

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/preview", response_model=PricingBreakdown)
def preview_order_pricing(payload: PricingPreviewRequest):
    """Calculate a pricing breakdown without persisting an order."""
    return calculate_order_total(
        subtotal=payload.subtotal,
        tax_rate=payload.tax_rate,
        coupon_discount_pct=payload.coupon_discount_pct,
    )


@router.post("", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order_endpoint(payload: OrderCreate, db: Session = Depends(get_db)):
    """Create a new order."""
    return create_order(db=db, payload=payload)


@router.get("", response_model=OrderListResponse)
def list_orders_endpoint(
    status_filter: Optional[str] = Query(default=None, alias="status"),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """List orders with optional status filtering and pagination."""
    items, total = list_orders(db=db, status=status_filter, page=page, page_size=page_size)
    return OrderListResponse(items=items, total=total, page=page, page_size=page_size)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order_endpoint(order_id: int, db: Session = Depends(get_db)):
    """Retrieve a single order by ID."""
    order = get_order_by_id(db=db, order_id=order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
