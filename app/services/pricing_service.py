"""Order pricing and coupon calculation service."""


def calculate_order_total(
    subtotal: float,
    tax_rate: float,
    coupon_discount_pct: float = 0.0,
) -> dict:
    """Calculate the pricing breakdown for an order.

    Coupon discounts apply to the subtotal before tax is calculated.
    Both ``tax_rate`` and ``coupon_discount_pct`` are expressed as percentages
    (for example, ``5.0`` for 5% and ``10.0`` for 10%).
    """
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative.")
    if tax_rate < 0 or coupon_discount_pct < 0 or coupon_discount_pct > 100:
        raise ValueError("Tax rate and coupon discount percentage must be valid non-negative values.")

    discount_amount = round(subtotal * (coupon_discount_pct / 100.0), 2)
    taxable_amount = round(subtotal - discount_amount, 2)
    tax_amount = round(taxable_amount * (tax_rate / 100.0), 2)
    final_total = round(taxable_amount + tax_amount, 2)

    return {
        "subtotal": round(subtotal, 2),
        "coupon_discount_pct": round(coupon_discount_pct, 2),
        "discount_amount": discount_amount,
        "taxable_amount": taxable_amount,
        "tax_rate": round(tax_rate, 2),
        "tax_amount": tax_amount,
        "final_total": final_total,
    }
