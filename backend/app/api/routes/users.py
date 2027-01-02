"""Authenticated user profile and admin-only user management endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, require_roles
from app.core.roles import UserRole
from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserProfileResponse, UserRoleUpdateRequest

router = APIRouter()


@router.get(
    "/me",
    response_model=UserProfileResponse,
    summary="Get the authenticated user's profile",
)
def read_current_user(
    current_user: User = Depends(get_current_user),
) -> User:
    return current_user


@router.get(
    "/",
    response_model=list[UserProfileResponse],
    summary="List users (admin only)",
)
def list_users(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_roles(UserRole.ADMIN)),
) -> list[User]:
    return list(db.scalars(select(User).order_by(User.id)).all())


@router.patch(
    "/{user_id}/role",
    response_model=UserProfileResponse,
    summary="Assign a user role (admin only)",
)
def update_user_role(
    user_id: int,
    payload: UserRoleUpdateRequest,
    db: Session = Depends(get_db),
    current_admin: User = Depends(require_roles(UserRole.ADMIN)),
) -> User:
    target = db.get(User, user_id)
    if target is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )

    if target.id == current_admin.id and payload.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An admin cannot remove their own admin role.",
        )

    target.role = payload.role.value
    db.commit()
    db.refresh(target)
    return target
