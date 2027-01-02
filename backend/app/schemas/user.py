"""User and role-management request schemas."""
from pydantic import BaseModel, ConfigDict

from app.core.roles import UserRole


class UserRoleUpdateRequest(BaseModel):
    role: UserRole


class UserProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    phone_number: str
    role: UserRole
    is_active: bool
    is_phone_verified: bool
