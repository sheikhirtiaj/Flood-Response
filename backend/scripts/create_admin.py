"""Create or promote the first Flood-Response administrator.

Run from the backend directory:
    python -m scripts.create_admin --phone 01XXXXXXXXX --name "Project Admin"

This is an operator-only bootstrap command. Never expose it as a public API.
"""
import argparse

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.user import User
from app.services.auth import normalize_phone_number


def main() -> None:
    parser = argparse.ArgumentParser(description="Create or promote a Flood-Response admin.")
    parser.add_argument("--phone", required=True, help="Bangladeshi mobile number")
    parser.add_argument("--name", required=True, help="Administrator's full name")
    args = parser.parse_args()

    phone = normalize_phone_number(args.phone)
    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.phone_number == phone))
        if user is None:
            user = User(
                full_name=args.name.strip(),
                phone_number=phone,
                role="admin",
                is_active=True,
                is_phone_verified=True,
            )
            db.add(user)
            action = "created"
        else:
            user.full_name = args.name.strip()
            user.role = "admin"
            user.is_active = True
            user.is_phone_verified = True
            action = "promoted"

        db.commit()
        print(f"Administrator {action}: {phone}")


if __name__ == "__main__":
    main()
