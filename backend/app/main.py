"""FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import APP_ENV, APP_NAME, APP_VERSION, CORS_ORIGINS

app = FastAPI(
    title=APP_NAME,
    description=(
        "Initial API foundation for the Flood-Response project. "
        "Live flood feeds and community reporting are not connected yet."
    ),
    version=APP_VERSION,
    openapi_url="/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
def root() -> dict[str, str]:
    """Provide a small welcome response and link to API documentation."""
    return {
        "message": "Flood-Response API is running.",
        "version": APP_VERSION,
        "environment": APP_ENV,
        "docs": "/docs",
    }
