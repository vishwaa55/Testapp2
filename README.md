# OrderDesk

OrderDesk is a lightweight Order Management REST API built with FastAPI, SQLAlchemy, SQLite, and Pydantic v2. It provides endpoints for order creation, pricing previews with coupon discounts and tax, order filtering and pagination, completion analytics, and order export file management.

## Features

- **Order Pricing & Coupon Calculation**: Computes subtotal, coupon discount, taxable amount, tax, and final order total.
- **Order Lifecycle Management**: Create, retrieve, filter by status, and paginate customer orders.
- **Order Analytics**: Aggregate counts of total, completed, pending, and cancelled orders along with completion rate.
- **Export Management**: Write and read order export files within the configured export directory.

## Project Structure

```text
Testapp2/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routers/
│   │   ├── orders.py
│   │   ├── analytics.py
│   │   └── exports.py
│   └── services/
│       ├── pricing_service.py
│       ├── order_service.py
│       ├── analytics_service.py
│       └── export_service.py
├── docs/
│   └── API_CONTRACT.md
├── tests/
│   ├── conftest.py
│   ├── test_smoke.py
│   └── demo/
│       ├── functional/
│       └── security/
├── .github/workflows/ci.yml
└── requirements.txt
```

## Installation

Python 3.11+ is recommended.

```bash
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Running the Application

```bash
uvicorn app.main:app --reload
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Running Tests

```bash
pytest -v
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Service health check |
| `POST` | `/orders/preview` | Preview order pricing breakdown |
| `POST` | `/orders` | Create a new order |
| `GET` | `/orders` | List orders with optional `status`, `page`, and `page_size` |
| `GET` | `/orders/{order_id}` | Fetch an order by ID |
| `GET` | `/analytics/summary` | Retrieve aggregate order analytics |
| `POST` | `/exports` | Write an export file |
| `GET` | `/exports?filename=...` | Read an exported file |

### Example Request & Response

**`POST /orders/preview`**

Request:
```json
{
  "subtotal": 1000.0,
  "tax_rate": 5.0,
  "coupon_discount_pct": 10.0
}
```

Response:
```json
{
  "subtotal": 1000.0,
  "coupon_discount_pct": 10.0,
  "discount_amount": 100.0,
  "taxable_amount": 900.0,
  "tax_rate": 5.0,
  "tax_amount": 45.0,
  "final_total": 945.0
}
```

See [docs/API_CONTRACT.md](docs/API_CONTRACT.md) for detailed business rules.
