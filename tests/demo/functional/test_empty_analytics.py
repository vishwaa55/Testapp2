"""Regression test for F-02: analytics summary on an empty database."""

from app.services.analytics_service import get_order_analytics


def test_empty_database_analytics_returns_zeros(db_session):
    """Analytics summary should return zero counts and 0.0% completion rate when no orders exist."""
    summary = get_order_analytics(db_session)

    assert summary["total_orders"] == 0
    assert summary["completed_orders"] == 0
    assert summary["pending_orders"] == 0
    assert summary["completion_rate"] == 0.0
