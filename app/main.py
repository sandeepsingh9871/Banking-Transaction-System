from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import accounts, auth
from app.core.config import settings
from app.db.base import Base
from app.db.engine import engine
from app.middleware.logging import LoggingMiddleware
from app.models import account, transaction, user

@asynccontextmanager
async def lifespan(application: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)
app.add_middleware(LoggingMiddleware)
app.include_router(auth.router, prefix="/api/v1")
app.include_router(accounts.router, prefix="/api/v1")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
