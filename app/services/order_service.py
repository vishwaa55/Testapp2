"""Order creation, retrieval, filtering, and pagination service."""

from typing import Optional, Tuple, List
from sqlalchemy.orm import Session
from app.models import Order
from app.schemas import OrderCreate
from app.services.pricing_service import calculate_order_total


def create_order(db: Session, payload: OrderCreate) -> Order:
    """Create and persist a new order with calculated pricing."""
    pricing = calculate_order_total(
        subtotal=payload.subtotal,
        tax_rate=payload.tax_rate,
        coupon_discount_pct=payload.coupon_discount_pct,
    )
    order = Order(
        customer_name=payload.customer_name,
        customer_email=payload.customer_email,
        status=payload.status,
        subtotal=pricing["subtotal"],
        tax_rate=pricing["tax_rate"],
        coupon_discount_pct=pricing["coupon_discount_pct"],
        discount_amount=pricing["discount_amount"],
        tax_amount=pricing["tax_amount"],
        total_amount=pricing["final_total"],
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


def get_order_by_id(db: Session, order_id: int) -> Optional[Order]:
    """Fetch a single order by its primary key."""
    return db.query(Order).filter(Order.id == order_id).first()


def list_orders(
    db: Session,
    status: Optional[str] = None,
    page: int = 1,
    page_size: int = 10,
) -> Tuple[List[Order], int]:
    """Return a paginated list of orders and the total matching count."""
    query = db.query(Order)
    if status is not None:
        query = query.filter(Order.status == status)
    query = query.order_by(Order.id.asc())
    total = query.count()
    offset = max(0, (page - 1) * page_size)
    items = query.offset(offset).limit(page_size).all()
    return items, total
