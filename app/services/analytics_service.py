"""Order analytics and summary reporting service."""

from sqlalchemy.orm import Session
from app.models import Order


def get_order_analytics(db: Session) -> dict:
    """Compute order count and completion rate metrics."""
    orders = db.query(Order).all()
    total_orders = len(orders)
    completed_orders = sum(1 for order in orders if order.status == "completed")
    pending_orders = sum(1 for order in orders if order.status == "pending")
    cancelled_orders = sum(1 for order in orders if order.status == "cancelled")

    if total_orders == 0:
        completion_rate = 0.0
    else:
        completion_rate = round((completed_orders / total_orders) * 100.0, 2)

    return {
        "total_orders": total_orders,
        "completed_orders": completed_orders,
        "pending_orders": pending_orders,
        "cancelled_orders": cancelled_orders,
        "completion_rate": completion_rate,
    }
