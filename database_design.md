# Database design

This is the logical design for the INR learning simulation. Migrations will define the physical schema.

```mermaid
erDiagram
    USERS o|--o{ ACCOUNTS : owns
    USERS ||--o{ AUTH_SESSIONS : has
    USERS ||--o{ TRANSACTIONS : initiates
    USERS ||--o{ IDEMPOTENCY_KEYS : submits
    USERS o|--o{ AUDIT_LOGS : triggers
    TRANSACTIONS ||--|{ LEDGER_ENTRIES : contains
    ACCOUNTS ||--o{ LEDGER_ENTRIES : receives
    TRANSACTIONS ||--o| IDEMPOTENCY_KEYS : resolves
    USERS {
        uuid id PK
        string email UK
        string password_hash
        string role
        datetime created_at
    }
    ACCOUNTS {
        uuid id PK
        uuid user_id FK
        string account_number UK
        string kind
        string status
        string currency
        decimal balance
    }
    TRANSACTIONS {
        uuid id PK
        string reference_id UK
        uuid initiated_by FK
        string type
        string status
        decimal amount
        datetime created_at
    }
    LEDGER_ENTRIES {
        uuid id PK
        uuid transaction_id FK
        uuid account_id FK
        string direction
        decimal amount
    }
    IDEMPOTENCY_KEYS {
        uuid id PK
        uuid user_id FK
        string key
        string request_hash
        uuid transaction_id FK
    }
    AUTH_SESSIONS {
        uuid id PK
        uuid user_id FK
        datetime expires_at
        datetime revoked_at
    }
    AUDIT_LOGS {
        uuid id PK
        uuid user_id FK
        string action
        datetime created_at
    }
```

## Rules and constraints

- Use UUID primary keys, foreign keys for references, and timezone-aware timestamps stored consistently in UTC.
- Store amounts and balances as NUMERIC(18,2). Use Python Decimal and reject excess decimal places before storage.
- Normalize email consistently before enforcing uniqueness. Account numbers and transaction references are unique.
- Account kind distinguishes customer accounts from the system clearing account. Customer accounts require an owner and a nonnegative balance. The system clearing account has no customer owner and may have a signed balance.
- In this simulation customer deposits are liabilities with credit-normal balances. The clearing account is an asset with a debit-normal balance. A deposit debits clearing and credits the customer. A withdrawal reverses those directions.
- Ledger amounts must be positive and directions must be debit or credit. Posted entries are immutable through the application. Each completed transaction must have equal total debits and credits in INR.
- A row-level CHECK cannot enforce totals across ledger rows. The transaction service must validate the full set before posting, and tests must verify reconciliation. Consider a deferred database constraint trigger when implementing stronger database enforcement.
- Idempotency keys are unique per user. Reserve the key and store the request hash and successful transaction reference in the same database transaction as the financial changes. The transaction reference may be null during reservation and must be populated before commit. Concurrent retries must wait for or resolve the unique-key conflict. A changed request with the same key is rejected. Failed operations leave no committed reservation.
- Sessions are checked for expiry and revocation on authenticated requests. Logout revokes the session.
- Audit events include action, outcome and safe identifiers as needed. Never store passwords, tokens or secrets in audit details.

## Indexes

Unique constraints cover email, account number, transaction reference and the user/key pair. Add indexes on accounts.user_id, ledger_entries.account_id, ledger_entries.transaction_id and transactions.created_at for common lookups. Consider composite indexes after checking real query plans.

## Example transfer

For a ₹500 transfer, the source receives a ₹500 debit and the destination receives a ₹500 credit. Both entries reference the same transaction. Update the source and destination balances in the same database transaction as the ledger entries.
