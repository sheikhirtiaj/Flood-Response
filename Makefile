.PHONY: api-install api-dev api-test infra-up infra-down

api-install:
	cd backend && python -m pip install -e '.[dev]'

api-dev:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

api-test:
	cd backend && pytest -q

infra-up:
	docker compose up --build -d

infra-down:
	docker compose down
