# Banking Transaction System

A Python and FastAPI banking simulation focused on transaction accounting, ledger entries, idempotent processing and PostgreSQL concurrency.

## View the demo

The read-only dashboard displays fictional accounts, simulated INR balances and debit and credit history. It runs independently of PostgreSQL.

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app.demo:app --host 127.0.0.1 --port 8001
```

Visit [http://127.0.0.1:8001](http://127.0.0.1:8001). See [the demo guide](docs/demo.md) for Docker instructions.

## Project areas

- `app/services/` contains financial posting and statement calculations.
- `app/models/` contains SQLAlchemy table definitions.
- `alembic/` contains database migrations.
- `tests/` contains financial, schema and demo tests.
- `docs/` contains architecture and design notes.

## Verification

```powershell
python -m pytest tests/test_demo.py tests/test_transaction_service.py tests/test_statement_service.py tests/test_transaction_schemas.py -v
```

PostgreSQL concurrency tests require a dedicated test database and are documented in [transaction processing](docs/transaction_processing.md).

## Project status

The dashboard is a read-only simulation. Financial services and API data schemas exist, while transaction HTTP integration and full application deployment remain unfinished. This project does not handle real funds.

## Automated daily update

GitHub Actions updates [daily-update.txt](daily-update.txt) once every day at 00:00 UTC and pushes a sequenced commit. The workflow can also be started manually from the repository's Actions tab:

1. Open **Daily repository update**.
2. Select **Run workflow**.

The workflow inspects the staged files and creates a file-specific commit summary. The sequenced update file produces messages such as `Update daily sequence to 1`.

