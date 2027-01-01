"""Non-sensitive system metadata endpoints."""

from fastapi import APIRouter

from app.core.config import APP_ENV, APP_NAME, APP_VERSION

router = APIRouter()


@router.get("/info", summary="Get API information")
def get_system_info() -> dict[str, str]:
    """Return basic API metadata without exposing secrets."""
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV,
    }
