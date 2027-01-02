"""Import all ORM models here so Alembic can discover their metadata."""
from app.models.otp_challenge import OTPChallenge
from app.models.user import User

__all__ = ["OTPChallenge", "User"]
