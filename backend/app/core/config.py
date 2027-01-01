"""Environment-backed settings for the Flood-Response API."""

import os

APP_NAME = "Flood-Response API"
APP_VERSION = "0.1.0"
APP_ENV = os.getenv("APP_ENV", "development")


def _parse_origins(raw_value: str) -> list[str]:
    """Parse a comma-separated CORS origin list."""
    return [origin.strip() for origin in raw_value.split(",") if origin.strip()]


CORS_ORIGINS = _parse_origins(
    os.getenv(
        "CORS_ORIGINS",
        "http://localhost:8081,http://127.0.0.1:8081",
    )
)
