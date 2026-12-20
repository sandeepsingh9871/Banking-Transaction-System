# Banking Transaction Processing System

## Project scope

This is a learning simulation of a bank's internal account and transaction services. It does not handle real funds or provide production banking compliance.

### Included

- Customer and administrator accounts with role-based access.
- Multiple INR bank accounts per customer.
- Simulated deposits, withdrawals and transfers between accounts.
- Transaction history, filtering, pagination and account statements.
- Double-entry ledger records and audit events.

### Excluded

- Real payment networks, bank integrations and movement of real money.
- Foreign currencies and currency conversion.
- Loans, interest calculations and overdrafts.
- Production identity verification and regulatory reporting.

## Functional requirements

- FR-01 - Customers can register with a unique email and a password.
- FR-02 - Customers can log in and log out. Logout revokes the associated session.
- FR-03 - Customers can view and update permitted fields in their own profile.
- FR-04 - Customers can create and view multiple bank accounts of their own.
- FR-05 - Administrators can activate or block accounts.
- FR-06 - Customers can deposit simulated funds into their active accounts.
- FR-07 - Customers can withdraw funds from their active accounts when sufficient funds are available.
- FR-08 - Customers can transfer funds from their active accounts to another active account.
- FR-09 - Each completed transaction has a unique reference, timestamp, type and status.
- FR-10 - Customers can view their transaction history, filter by date and type, and search by reference.
- FR-11 - Customers can request a statement for one of their accounts over a date range.
- FR-12 - The system records balanced debit and credit entries for each completed financial transaction.
- FR-13 - The system recognizes retries using an idempotency key and rejects reuse with different request data.
- FR-14 - The system records audit events for important actions, including account status changes.

## Non-functional requirements

- NFR-01 - Security: Store passwords using a modern password hash and require authentication for private endpoints.
- NFR-02 - Privacy: Enforce account ownership and role permissions. Never log passwords, tokens or secrets.
- NFR-03 - Consistency: Commit balance changes and ledger entries together. Total debits must equal total credits per completed transaction.
- NFR-04 - Reliability: Roll back financial changes on failure and prevent negative customer balances, including during concurrent requests.
- NFR-05 - Precision: Store INR amounts as fixed-precision decimals and reject invalid or non-positive amounts.
- NFR-06 - Performance: Paginate history results and index fields used in common lookups.
- NFR-07 - Maintainability: Separate API routes, business logic and database access.
- NFR-08 - Testability: Automatically test authentication, authorization, duplicate requests, rollback and concurrent withdrawals.
- NFR-09 - Traceability: Record transaction references and timestamps so completed movements can be reconciled with ledger entries.
- NFR-10 - Availability protection: Limit repeated requests to sensitive endpoints and return clear errors without exposing internal details.
