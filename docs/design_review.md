# Phase 1 design review

## Review checklist

| Area | Design decision |
|---|---|
| Scope | INR simulation, no real funds, loans or external payment networks |
| Access | Customers access their own accounts, administrators manage account status |
| Integrity | Balance changes and balanced ledger entries commit together |
| Concurrency | Lock account rows in a consistent order and check balances under lock |
| Retries | Unique user/key pair and request hash prevent duplicate processing |
| Precision | Decimal amounts in Python and NUMERIC(18,2) in PostgreSQL |
| Traceability | Unique transaction references, ledger entries and safe audit events |
| Security | Password hashing, JWT sessions, revocation and rate limiting |
| Testing | Exercise ownership, invalid amounts, rollback, retries and concurrent withdrawals against PostgreSQL |

## Decisions to verify during implementation

- Test that the service cannot post an unbalanced ledger and that balance snapshots reconcile with ledger entries.
- Test concurrent requests with the same idempotency key and with different payloads.
- Verify that account blocking and transaction processing coordinate through row locks.
- Verify that customer registration cannot assign an administrator role.
- Test that revoked sessions cannot authenticate and that errors do not leak secrets.

## Phase 1 outcome

Requirements, a transfer use case, architecture, a logical database design and the ER diagram are documented. Physical schema details and enforcement tests remain for implementation.
