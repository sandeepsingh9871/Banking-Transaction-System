from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.account import AccountCreate, AccountResponse
from app.services.account_service import create_account, list_accounts

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("", response_model=AccountResponse, status_code=201)
def create(payload: AccountCreate, db: Session = Depends(get_db)) -> AccountResponse:
    return create_account(db, payload)


@router.get("", response_model=list[AccountResponse])
def list_all(db: Session = Depends(get_db)) -> list[AccountResponse]:
    return list_accounts(db)
