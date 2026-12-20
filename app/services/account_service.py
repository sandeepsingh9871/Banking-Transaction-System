from sqlalchemy.orm import Session

from app.models.account import Account
from app.schemas.account import AccountCreate


def create_account(db: Session, account: AccountCreate) -> Account:
    entity = Account(**account.model_dump())
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity


def list_accounts(db: Session) -> list[Account]:
    return db.query(Account).all()
