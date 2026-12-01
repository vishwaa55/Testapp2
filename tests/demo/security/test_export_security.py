"""Security regression tests for S-01: export path traversal (CWE-22)."""

import pytest
from app.services import export_service


def test_legitimate_export_read_succeeds(tmp_path, monkeypatch):
    """Reading a file inside EXPORT_DIR must succeed."""
    allowed_dir = tmp_path / "exports"
    allowed_dir.mkdir()
    monkeypatch.setattr(export_service, "EXPORT_DIR", str(allowed_dir))

    export_service.write_exported_file("invoice_101.txt", "Order #101 Total: 945.00")
    content = export_service.read_exported_file("invoice_101.txt")

    assert content == "Order #101 Total: 945.00"


def test_path_traversal_is_rejected(tmp_path, monkeypatch):
    """Attempting to traverse outside EXPORT_DIR must be rejected."""
    allowed_dir = tmp_path / "exports"
    allowed_dir.mkdir()
    outside_file = tmp_path / "outside_secret.txt"
    outside_file.write_text("SAFE_TEST_OUTSIDE_MARKER", encoding="utf-8")

    monkeypatch.setattr(export_service, "EXPORT_DIR", str(allowed_dir))

    with pytest.raises((ValueError, PermissionError, OSError)):
        content = export_service.read_exported_file("../outside_secret.txt")
        assert "SAFE_TEST_OUTSIDE_MARKER" not in content
