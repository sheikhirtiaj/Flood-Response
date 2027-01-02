"""OTP generation, hashing, and development-only delivery."""
import hashlib
import hmac
import logging
import secrets

from app.core.config import APP_ENV, OTP_PEPPER

logger = logging.getLogger(__name__)


def generate_otp() -> str:
    """Return a cryptographically random six-digit OTP."""
    return f"{secrets.randbelow(900_000) + 100_000:06d}"


def hash_otp(phone_number: str, code: str) -> str:
    """Hash an OTP with a server-side pepper and the destination phone number."""
    message = f"{phone_number}:{code}".encode("utf-8")
    return hmac.new(OTP_PEPPER.encode("utf-8"), message, hashlib.sha256).hexdigest()


def verify_otp_hash(phone_number: str, code: str, expected_hash: str) -> bool:
    """Compare OTP hashes in constant time."""
    return hmac.compare_digest(hash_otp(phone_number, code), expected_hash)


def deliver_otp(phone_number: str, code: str) -> None:
    """
    Development delivery adapter.

    A real SMS provider must replace this adapter before staging/production.
    OTPs are deliberately never printed outside development.
    """
    if APP_ENV != "development":
        raise RuntimeError(
            "No SMS provider is configured. Configure an SMS delivery adapter "
            "before using OTP authentication outside development."
        )

    logger.warning("DEVELOPMENT OTP for %s: %s", phone_number, code)
