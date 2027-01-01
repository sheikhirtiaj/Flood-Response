"""Health-check endpoint."""

from fastapi import APIRouter

from app.core.config import APP_VERSION

router = APIRouter()


@router.get("/health", summary="Check API health", tags=["health"])
def health_check() -> dict[str, str]:
    """Return a lightweight liveness response."""
    return {
        "status": "ok",
        "service": "flood-response-api",
        "version": APP_VERSION,
    }
