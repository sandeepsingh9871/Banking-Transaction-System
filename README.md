# Banking Transaction System

A modular FastAPI banking API scaffold.

## Structure

- `app/core` - configuration, security, and logging
- `app/db` - database engine and sessions
- `app/models` - SQLAlchemy entities
- `app/schemas` - Pydantic models
- `app/services` - business logic
- `app/api` - versioned API routers
- `app/middleware` - HTTP middleware
- `alembic` - database migrations
- `tests` - automated tests
- `docs` - architecture documentation

## Local Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Docker

```powershell
docker compose up --build
```

## Tests

```powershell
pytest
```
