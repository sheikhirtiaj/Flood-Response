# Flood-Response API

FastAPI backend for the Flood-Response mobile project.

## Local development

From the repository root, copy `.env.example` to `.env` and adjust local values.
Never commit `.env` or real secrets.

Start PostgreSQL/PostGIS and the API with Docker Compose:

```powershell
docker compose up --build
```

The API container applies database migrations before starting FastAPI.
API documentation: <http://localhost:8000/docs>

## Phone OTP authentication

- `POST /api/v1/auth/register/request-otp` — request a registration OTP.
- `POST /api/v1/auth/login/request-otp` — request a login OTP.
- `POST /api/v1/auth/verify-otp` — verify an OTP and receive a JWT.

During local development, the OTP is printed in the API container logs:

```powershell
docker compose logs -f api
```

The development console delivery adapter is not an SMS service. Configure a real SMS provider before using this flow outside development.

## Roles and protected user endpoints

Roles: `resident`, `volunteer`, and `admin`.

- `GET /api/v1/users/me` — authenticated user's profile.
- `GET /api/v1/users/` — admin-only user listing.
- `PATCH /api/v1/users/{user_id}/role` — admin-only role assignment.

Public registration always creates a `resident`. Users cannot select `volunteer` or `admin` during registration.

To bootstrap the first administrator after the database migration has completed, run:

```powershell
docker compose exec api python -m scripts.create_admin --phone 01XXXXXXXXX --name "Project Admin"
```

This is a local operator command, not a public endpoint. Protect access to the machine and database.

## Tests

From the `backend` directory:

```powershell
python -m pip install -e ".[dev]"
pytest -q
```
