# Banking Use Cases

## UC-01 - Transfer money

### Actor

An authenticated customer transferring funds from an account they own.

### Preconditions

- The customer is authenticated and authorized to use the source account.
- Both accounts exist, are active and use INR.
- The accounts are different and the amount is positive, with at most two decimal places.

### Happy path

1. The customer submits the destination account, amount and an idempotency key.
2. The system validates the request and checks the customer's ownership of the source account.
3. The system checks the idempotency key and locks both accounts in a consistent order.
4. The system verifies that both accounts are active and the sender has enough funds.
5. The system updates both balances and records equal debit and credit entries in one database transaction.
6. The system commits the changes and returns the transaction reference and success status.

### Failure scenarios

- Insufficient funds or a blocked account - reject the transfer without changing balances.
- Same key and same request - return the original result without moving money again.
- Same key and different request - reject the conflicting request.
- Database failure before commit - roll back all financial changes and return a safe error if possible.
- Response lost after commit - the client retries with the same key to retrieve the original result.

### Postconditions

On success, both balances reflect the transfer and total debits equal total credits. On failure before commit, neither balance changes and no partial ledger entries remain.

### Example

A sender with ₹2,000 transfers ₹750 to a recipient with ₹500. Both balances become ₹1,250. Their combined balance remains ₹2,500.
