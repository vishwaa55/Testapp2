"""Order export and download endpoints."""

from fastapi import APIRouter, HTTPException, Query, status

from app.schemas import ExportReadResponse, ExportWriteRequest
from app.services.export_service import read_exported_file, write_exported_file

router = APIRouter(prefix="/exports", tags=["exports"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_export_endpoint(payload: ExportWriteRequest):
    """Create an export file in the export directory."""
    try:
        path = write_exported_file(filename=payload.filename, content=payload.content)
    except (ValueError, PermissionError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"filename": payload.filename, "path": path}


@router.get("", response_model=ExportReadResponse)
def read_export_endpoint(filename: str = Query(..., min_length=1)):
    """Read an exported file by filename."""
    try:
        content = read_exported_file(filename=filename)
    except (ValueError, PermissionError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Exported file not found") from exc
    return ExportReadResponse(filename=filename, content=content)
