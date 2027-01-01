# Flood-Response API

FastAPI service for the Flood-Response mobile project.

## Local development

```bash
python -m venv .venv
python -m pip install -e '.[dev]'
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Run tests with `pytest -q`. API docs are available at `/docs`.

The current API is a Day 1 foundation only. It does not yet query PostGIS or connect to official flood-data feeds.
