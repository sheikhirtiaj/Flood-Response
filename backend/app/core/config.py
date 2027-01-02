"""Environment-backed settings for the Flood-Response API."""
import os

from dotenv import find_dotenv, load_dotenv

_dotenv_path = find_dotenv(usecwd=True)
if _dotenv_path:
    load_dotenv(_dotenv_path)

APP_NAME = "Flood-Response API"
APP_VERSION = "0.1.0"
APP_ENV = os.getenv("APP_ENV", "development").lower()


def _parse_origins(raw_value: str) -> list[str]:
    """Parse a comma-separated CORS origin list."""
    return [origin.strip() for origin in raw_value.split(",") if origin.strip()]


CORS_ORIGINS = _parse_origins(
    os.getenv(
        "CORS_ORIGINS",
        "http://localhost:8081,http://127.0.0.1:8081",
    )
)

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./flood_response.db")
JWT_SECRET_KEY = os.getenv(
    "JWT_SECRET_KEY",
    "dev-only-secret-change-this-before-deployment-32chars",
)
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

OTP_PEPPER = os.getenv("OTP_PEPPER", JWT_SECRET_KEY)
OTP_EXPIRE_MINUTES = int(os.getenv("OTP_EXPIRE_MINUTES", "5"))
OTP_MAX_ATTEMPTS = int(os.getenv("OTP_MAX_ATTEMPTS", "5"))
OTP_RESEND_COOLDOWN_SECONDS = int(os.getenv("OTP_RESEND_COOLDOWN_SECONDS", "60"))

if APP_ENV == "production" and JWT_SECRET_KEY.startswith("dev-only-"):
    raise RuntimeError("Set a strong JWT_SECRET_KEY before running in production.")
if APP_ENV == "production" and OTP_PEPPER == JWT_SECRET_KEY:
    raise RuntimeError("Set a separate OTP_PEPPER before running in production.")
