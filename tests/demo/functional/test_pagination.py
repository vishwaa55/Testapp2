"""Regression test for F-04: deterministic order pagination."""

from app.schemas import OrderCreate
from app.services.order_service import create_order


def test_order_pagination_boundaries(client, db_session):
    """Pagination must return non-overlapping, deterministic slices across pages."""
    created_ids = []
    for idx in range(1, 8):
        order = create_order(
            db_session,
            OrderCreate(
                customer_name=f"Customer {idx}",
                customer_email=f"customer{idx}@example.com",
                status="pending",
                subtotal=100.0 * idx,
                tax_rate=0.0,
                coupon_discount_pct=0.0,
            ),
        )
        created_ids.append(order.id)

    page1 = client.get("/orders", params={"page": 1, "page_size": 3}).json()
    page2 = client.get("/orders", params={"page": 2, "page_size": 3}).json()
    page3 = client.get("/orders", params={"page": 3, "page_size": 3}).json()
    page4 = client.get("/orders", params={"page": 4, "page_size": 3}).json()

    assert [item["id"] for item in page1["items"]] == created_ids[0:3]
    assert [item["id"] for item in page2["items"]] == created_ids[3:6]
    assert [item["id"] for item in page3["items"]] == created_ids[6:7]
    assert page4["items"] == []
