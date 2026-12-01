"""FastAPI application entrypoint for OrderDesk."""

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database import Base, engine
from app.routers import analytics, exports, orders


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Ensure database tables exist on startup."""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="OrderDesk API",
    description="Order Management, Pricing, Analytics, and Export API.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(orders.router)
app.include_router(analytics.router)
app.include_router(exports.router)


@app.get("/health")
def health_check():
    """Service health check endpoint."""
    return {"status": "ok", "service": "orderdesk"}
