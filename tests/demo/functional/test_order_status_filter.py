"""Regression test for F-03: order status filtering."""

from app.schemas import OrderCreate
from app.services.order_service import create_order


def test_filter_orders_by_status(client, db_session):
    """GET /orders?status=pending must return only pending orders."""
    seed_orders = [
        ("Alice", "alice@example.com", "pending", 100.0),
        ("Bob", "bob@example.com", "completed", 150.0),
        ("Charlie", "charlie@example.com", "pending", 200.0),
        ("Diana", "diana@example.com", "cancelled", 250.0),
    ]
    for name, email, status, subtotal in seed_orders:
        create_order(
            db_session,
            OrderCreate(
                customer_name=name,
                customer_email=email,
                status=status,
                subtotal=subtotal,
                tax_rate=0.0,
                coupon_discount_pct=0.0,
            ),
        )

    response = client.get("/orders", params={"status": "pending"})
    assert response.status_code == 200
    data = response.json()

    returned_statuses = [item["status"] for item in data["items"]]
    assert data["total"] == 2, f"Expected 2 pending orders, got total={data['total']}"
    assert len(data["items"]) == 2
    assert all(s == "pending" for s in returned_statuses), (
        f"Expected only 'pending' orders, got statuses={returned_statuses}"
    )
