"""Phone OTP registration/login business logic and JWT issuance."""
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    JWT_ALGORITHM,
    JWT_SECRET_KEY,
    OTP_EXPIRE_MINUTES,
    OTP_MAX_ATTEMPTS,
    OTP_RESEND_COOLDOWN_SECONDS,
)
from app.models.otp_challenge import OTPChallenge
from app.models.user import User
from app.schemas.auth import LoginOTPRequest, RegisterOTPRequest, VerifyOTPRequest
from app.services.otp import deliver_otp, generate_otp, hash_otp, verify_otp_hash


def normalize_phone_number(phone_number: str) -> str:
    """Normalize accepted Bangladeshi mobile numbers to +880 format."""
    value = phone_number.strip()
    if value.startswith("01"):
        return "+88" + value
    return value


def _utc(value: datetime) -> datetime:
    """Make SQLite's naive datetime values comparable with UTC timestamps."""
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def _check_resend_cooldown(db: Session, phone: str, purpose: str) -> None:
    latest = db.scalar(
        select(OTPChallenge)
        .where(OTPChallenge.phone_number == phone, OTPChallenge.purpose == purpose)
        .order_by(OTPChallenge.created_at.desc(), OTPChallenge.id.desc())
        .limit(1)
    )
    if latest and (datetime.now(timezone.utc) - _utc(latest.created_at)).total_seconds() < OTP_RESEND_COOLDOWN_SECONDS:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Please wait {OTP_RESEND_COOLDOWN_SECONDS} seconds before requesting another OTP.",
        )


def _create_challenge(
    db: Session, phone: str, purpose: str, full_name: str | None = None
) -> None:
    _check_resend_cooldown(db, phone, purpose)
    code = generate_otp()
    challenge = OTPChallenge(
        phone_number=phone,
        purpose=purpose,
        code_hash=hash_otp(phone, code),
        full_name=full_name,
        attempts=0,
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=OTP_EXPIRE_MINUTES),
    )
    db.add(challenge)
    db.commit()
    deliver_otp(phone, code)


def request_registration_otp(payload: RegisterOTPRequest, db: Session) -> None:
    phone = normalize_phone_number(payload.phone_number)
    existing = db.scalar(select(User).where(User.phone_number == phone))
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account already exists for this phone number. Please log in.",
        )
    _create_challenge(db, phone, "register", payload.full_name.strip())


def request_login_otp(payload: LoginOTPRequest, db: Session) -> None:
    phone = normalize_phone_number(payload.phone_number)
    user = db.scalar(select(User).where(User.phone_number == phone))
    # Return the same public response whether or not the account exists.
    if not user or not user.is_active:
        return
    _create_challenge(db, phone, "login")


def _create_access_token(user: User) -> str:
    now = datetime.now(timezone.utc)
    expires_at = now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": str(user.id),
        "role": user.role,
        "iat": now,
        "exp": expires_at,
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


def verify_otp_and_issue_token(payload: VerifyOTPRequest, db: Session) -> tuple[str, User]:
    phone = normalize_phone_number(payload.phone_number)
    challenge = db.scalar(
        select(OTPChallenge)
        .where(
            OTPChallenge.phone_number == phone,
            OTPChallenge.purpose == payload.purpose,
            OTPChallenge.consumed_at.is_(None),
        )
        .order_by(OTPChallenge.created_at.desc(), OTPChallenge.id.desc())
        .limit(1)
    )

    if not challenge:
        raise HTTPException(status_code=400, detail="No active OTP challenge found. Request a new OTP.")

    now = datetime.now(timezone.utc)
    if _utc(challenge.expires_at) <= now:
        challenge.consumed_at = now
        db.commit()
        raise HTTPException(status_code=400, detail="OTP has expired. Request a new OTP.")

    if challenge.attempts >= OTP_MAX_ATTEMPTS:
        challenge.consumed_at = now
        db.commit()
        raise HTTPException(status_code=429, detail="Too many incorrect attempts. Request a new OTP.")

    if not verify_otp_hash(phone, payload.code, challenge.code_hash):
        challenge.attempts += 1
        if challenge.attempts >= OTP_MAX_ATTEMPTS:
            challenge.consumed_at = now
        db.commit()
        raise HTTPException(status_code=400, detail="Invalid OTP.")

    challenge.consumed_at = now

    if payload.purpose == "register":
        existing = db.scalar(select(User).where(User.phone_number == phone))
        if existing:
            db.commit()
            raise HTTPException(status_code=409, detail="An account already exists. Please log in.")
        user = User(
            full_name=challenge.full_name or "Flood-Response User",
            phone_number=phone,
            role="resident",
            is_active=True,
            is_phone_verified=True,
        )
        db.add(user)
    else:
        user = db.scalar(select(User).where(User.phone_number == phone))
        if not user or not user.is_active:
            db.commit()
            raise HTTPException(status_code=401, detail="Account is unavailable.")

    db.commit()
    db.refresh(user)
    return _create_access_token(user), user
