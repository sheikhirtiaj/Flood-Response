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

## Tests

From the `backend` directory:

```powershell
python -m pip install -e ".[dev]"
pytest -q
```
