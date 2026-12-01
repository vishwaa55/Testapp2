"""Basic application smoke tests."""


def test_health_endpoint(client):
    """Health check should return 200 OK."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "orderdesk"}


def test_create_and_fetch_order_without_coupon(client):
    """Creating and retrieving an order without a coupon should succeed."""
    payload = {
        "customer_name": "Alice Mercer",
        "customer_email": "alice@example.com",
        "status": "pending",
        "subtotal": 200.0,
        "tax_rate": 5.0,
        "coupon_discount_pct": 0.0,
    }
    create_resp = client.post("/orders", json=payload)
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["total_amount"] == 210.0

    get_resp = client.get(f"/orders/{created['id']}")
    assert get_resp.status_code == 200
    assert get_resp.json()["customer_name"] == "Alice Mercer"
