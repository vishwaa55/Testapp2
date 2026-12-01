# OrderDesk API Contract & Business Rules

This document defines the expected functional and security behaviour for OrderDesk.

## 1. Order Pricing & Coupon Calculation

- `tax_rate` and `coupon_discount_pct` are percentages in `[0.0, 100.0]`.
- Coupon discounts are applied **before** tax:
  - `discount_amount = round(subtotal * (coupon_discount_pct / 100.0), 2)`
  - `taxable_amount = round(subtotal - discount_amount, 2)`
  - `tax_amount = round(taxable_amount * (tax_rate / 100.0), 2)`
  - `final_total = round(taxable_amount + tax_amount, 2)`
- Example: `subtotal=1000.0`, `coupon_discount_pct=10.0`, `tax_rate=5.0` produces `discount_amount=100.0`, `taxable_amount=900.0`, `tax_amount=45.0`, and `final_total=945.0`.

## 2. Analytics

- `GET /analytics/summary` returns:
  - `total_orders`: total number of orders
  - `completed_orders`: count of orders with `status == "completed"`
  - `pending_orders`: count of orders with `status == "pending"`
  - `cancelled_orders`: count of orders with `status == "cancelled"`
  - `completion_rate`: `(completed_orders / total_orders) * 100.0` rounded to 2 decimal places
- When `total_orders == 0`, all counts are `0` and `completion_rate` is `0.0`.

## 3. Order Filtering & Pagination

- `GET /orders` accepts optional `status`, `page` (1-indexed, default `1`), and `page_size` (default `10`).
- When `status` is provided, only orders matching that exact status are returned, and `total` reflects the filtered count.
- Orders are sorted deterministically by `id` ascending.
- Page `p` with size `s` skips `(p - 1) * s` records and returns at most `s` records, with no duplicates or skipped items across pages.
- Requesting a page beyond the available range returns an empty `items` list.

## 4. Export & Download

- Export files are stored inside `EXPORT_DIR`.
- `read_exported_file(filename)` and `GET /exports?filename=...` must only read files located inside `EXPORT_DIR`.
- Any path traversal attempt (such as `../outside_secret.txt` or absolute paths escaping `EXPORT_DIR`) must be rejected with `ValueError` or `PermissionError`.
