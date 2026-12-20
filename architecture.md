# System architecture

## Overview

We will build a modular monolith with FastAPI, SQLAlchemy and PostgreSQL. One application keeps local development simple while separating responsibilities.

```mermaid
flowchart TD
    Client[Customer or Postman] --> API[FastAPI routes]
    API --> Auth[Authentication and authorization]
    API --> Validation[Pydantic validation]
    Auth --> Service[Banking services]
    Validation --> Service
    Service --> DB[SQLAlchemy]
    DB --> PG[(PostgreSQL)]
```

## Responsibilities

- Routes translate HTTP requests and responses.
- Pydantic validates input formats and output shapes.
- Authentication validates the JWT and checks the associated session. Authorization checks roles and account ownership.
- Services enforce banking rules, coordinate locks and manage database transaction boundaries.
- SQLAlchemy provides parameterized database access and a session for each unit of work.
- PostgreSQL stores records and enforces constraints and row locks.

## Transfer flow

1. Authenticate the customer and validate the request.
2. Start a database transaction and reserve or look up the idempotency key.
3. Lock source and destination rows in a consistent order. Check ownership, status and available balance while holding the locks.
4. Update balances, write balanced ledger entries and save the successful result with the key.
5. Commit, then return the reference. Roll back all financial changes if an error occurs before commit.
6. If the response is lost, retry with the same key to retrieve the committed result.

Deposits and withdrawals also lock the system clearing account when updating its balance. Use the same ordering rule for all account locks.

## Security and scope

Hash passwords, keep secrets in environment configuration, revoke sessions on logout and limit requests to sensitive endpoints. Return safe errors and avoid logging credentials or private financial details. Admin privileges must be provisioned separately from public registration.

The simulation has no external payment integration. A production bank would need substantially more controls, independent review, regulatory work and operational safeguards.
