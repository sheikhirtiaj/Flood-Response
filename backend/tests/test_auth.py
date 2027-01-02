"""Tests for phone OTP registration, login, and JWT issuance."""
from app.models.user import User


def test_registration_otp_creates_verified_resident_and_jwt(client, captured_otps):
    request_response = client.post(
        "/api/v1/auth/register/request-otp",
        json={"phone_number": "01712345678", "full_name": "Test Resident"},
    )
    assert request_response.status_code == 202
    assert "+8801712345678" in captured_otps

    verify_response = client.post(
        "/api/v1/auth/verify-otp",
        json={
            "phone_number": "01712345678",
            "code": captured_otps["+8801712345678"],
            "purpose": "register",
        },
    )
    assert verify_response.status_code == 200
    body = verify_response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]
    assert body["user"]["phone_number"] == "+8801712345678"
    assert body["user"]["role"] == "resident"
    assert body["user"]["is_phone_verified"] is True


def test_login_otp_issues_token_for_existing_user(client, db_session, captured_otps):
    user = User(
        full_name="Existing Resident",
        phone_number="+8801812345678",
        role="resident",
        is_active=True,
        is_phone_verified=True,
    )
    db_session.add(user)
    db_session.commit()

    request_response = client.post(
        "/api/v1/auth/login/request-otp",
        json={"phone_number": "01812345678"},
    )
    assert request_response.status_code == 202
    code = captured_otps["+8801812345678"]

    verify_response = client.post(
        "/api/v1/auth/verify-otp",
        json={
            "phone_number": "01812345678",
            "code": code,
            "purpose": "login",
        },
    )
    assert verify_response.status_code == 200
    assert verify_response.json()["user"]["id"] == user.id


def test_incorrect_otp_is_rejected(client, captured_otps):
    client.post(
        "/api/v1/auth/register/request-otp",
        json={"phone_number": "01912345678", "full_name": "Wrong Code Test"},
    )
    response = client.post(
        "/api/v1/auth/verify-otp",
        json={
            "phone_number": "01912345678",
            "code": "000000",
            "purpose": "register",
        },
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid OTP."


def test_otp_cannot_be_reused(client, captured_otps):
    client.post(
        "/api/v1/auth/register/request-otp",
        json={"phone_number": "01612345678", "full_name": "One Time Test"},
    )
    code = captured_otps["+8801612345678"]
    payload = {
        "phone_number": "01612345678",
        "code": code,
        "purpose": "register",
    }

    first = client.post("/api/v1/auth/verify-otp", json=payload)
    second = client.post("/api/v1/auth/verify-otp", json=payload)

    assert first.status_code == 200
    assert second.status_code == 400
