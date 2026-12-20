from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class AccountCreate(BaseModel):
    owner_name: str
    account_number: str
    balance: Decimal = Decimal("0.00")


class AccountResponse(AccountCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
