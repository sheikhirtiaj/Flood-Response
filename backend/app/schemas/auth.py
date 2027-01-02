"""Request and response schemas for phone OTP authentication."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


PHONE_PATTERN = r"^(?:\+8801[3-9]\d{8}|01[3-9]\d{8})$"


class RegisterOTPRequest(BaseModel):
    phone_number: str = Field(pattern=PHONE_PATTERN)
    full_name: str = Field(min_length=2, max_length=100)


class LoginOTPRequest(BaseModel):
    phone_number: str = Field(pattern=PHONE_PATTERN)


class VerifyOTPRequest(BaseModel):
    phone_number: str = Field(pattern=PHONE_PATTERN)
    code: str = Field(pattern=r"^\d{6}$")
    purpose: Literal["register", "login"]


class MessageResponse(BaseModel):
    message: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    phone_number: str
    role: str
    is_active: bool
    is_phone_verified: bool


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse
