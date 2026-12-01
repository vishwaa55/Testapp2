"""Regression test for F-01: coupon discount calculation before tax."""

from app.services.pricing_service import calculate_order_total


def test_coupon_discount_applied_before_tax():
    """Coupon discount must reduce the taxable subtotal before tax is computed."""
    result = calculate_order_total(
        subtotal=1000.0,
        tax_rate=5.0,
        coupon_discount_pct=10.0,
    )

    assert result["discount_amount"] == 100.0, (
        f"app/services/pricing_service.py::calculate_order_total expected discount_amount=100.0, "
        f"got {result['discount_amount']}"
    )
    assert result["taxable_amount"] == 900.0, (
        f"app/services/pricing_service.py::calculate_order_total expected taxable_amount=900.0 "
        f"(subtotal 1000.0 minus 10% discount 100.0), got {result['taxable_amount']}"
    )
    assert result["tax_amount"] == 45.0, (
        f"app/services/pricing_service.py::calculate_order_total expected tax_amount=45.0, "
        f"got {result['tax_amount']}"
    )
    assert result["final_total"] == 945.0, (
        f"app/services/pricing_service.py::calculate_order_total expected final_total=945.0, "
        f"got {result['final_total']}"
    )
