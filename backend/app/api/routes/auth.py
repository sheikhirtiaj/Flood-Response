"""Phone-number OTP authentication endpoints."""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.config import ACCESS_TOKEN_EXPIRE_MINUTES, OTP_EXPIRE_MINUTES
from app.db.session import get_db
from app.schemas.auth import (
    LoginOTPRequest,
    MessageResponse,
    RegisterOTPRequest,
    TokenResponse,
    UserResponse,
    VerifyOTPRequest,
)
from app.services.auth import (
    request_login_otp,
    request_registration_otp,
    verify_otp_and_issue_token,
)

router = APIRouter()


@router.post(
    "/register/request-otp",
    response_model=MessageResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Request an OTP to register a resident account",
)
def register_request_otp(payload: RegisterOTPRequest, db: Session = Depends(get_db)):
    request_registration_otp(payload, db)
    return MessageResponse(
        message=f"If eligible, an OTP will be sent. It expires in {OTP_EXPIRE_MINUTES} minutes."
    )


@router.post(
    "/login/request-otp",
    response_model=MessageResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Request an OTP to log in",
)
def login_request_otp(payload: LoginOTPRequest, db: Session = Depends(get_db)):
    request_login_otp(payload, db)
    return MessageResponse(
        message=f"If an active account exists, an OTP will be sent. It expires in {OTP_EXPIRE_MINUTES} minutes."
    )


@router.post(
    "/verify-otp",
    response_model=TokenResponse,
    summary="Verify an OTP and receive a JWT access token",
)
def verify_otp(payload: VerifyOTPRequest, db: Session = Depends(get_db)):
    access_token, user = verify_otp_and_issue_token(payload, db)
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        user=UserResponse.model_validate(user),
    )
