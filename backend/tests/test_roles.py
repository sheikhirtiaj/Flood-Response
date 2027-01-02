"""Tests for JWT-protected user profiles and admin-only role management."""
from app.models.user import User
from app.services.auth import _create_access_token


def make_user(db_session, phone: str, role: str, name: str) -> User:
    user = User(
        full_name=name,
        phone_number=phone,
        role=role,
        is_active=True,
        is_phone_verified=True,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


def auth_header(user: User) -> dict[str, str]:
    return {"Authorization": f"Bearer {_create_access_token(user)}"}


def test_profile_requires_authentication(client):
    response = client.get("/api/v1/users/me")
    assert response.status_code == 401


def test_resident_can_read_own_profile_but_cannot_list_users(
    client, db_session
):
    resident = make_user(db_session, "+8801711111111", "resident", "Resident One")

    profile = client.get("/api/v1/users/me", headers=auth_header(resident))
    assert profile.status_code == 200
    assert profile.json()["role"] == "resident"

    users = client.get("/api/v1/users/", headers=auth_header(resident))
    assert users.status_code == 403


def test_admin_can_list_users_and_assign_volunteer_role(
    client, db_session
):
    admin = make_user(db_session, "+8801722222222", "admin", "Project Admin")
    resident = make_user(db_session, "+8801733333333", "resident", "New Volunteer")

    headers = auth_header(admin)
    listing = client.get("/api/v1/users/", headers=headers)
    assert listing.status_code == 200
    assert len(listing.json()) == 2

    update = client.patch(
        f"/api/v1/users/{resident.id}/role",
        headers=headers,
        json={"role": "volunteer"},
    )
    assert update.status_code == 200
    assert update.json()["role"] == "volunteer"


def test_volunteer_cannot_assign_roles(client, db_session):
    volunteer = make_user(
        db_session, "+8801744444444", "volunteer", "Verified Volunteer"
    )
    resident = make_user(
        db_session, "+8801755555555", "resident", "Ordinary Resident"
    )

    response = client.patch(
        f"/api/v1/users/{resident.id}/role",
        headers=auth_header(volunteer),
        json={"role": "admin"},
    )
    assert response.status_code == 403


def test_admin_cannot_demote_themselves(client, db_session):
    admin = make_user(db_session, "+8801766666666", "admin", "Only Admin")

    response = client.patch(
        f"/api/v1/users/{admin.id}/role",
        headers=auth_header(admin),
        json={"role": "resident"},
    )
    assert response.status_code == 400
