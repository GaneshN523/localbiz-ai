
from collections.abc import Generator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.repositories.business_repository import BusinessRepository
from app.services.business_service import BusinessService


def get_db() -> Generator[Session, None, None]:

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def get_business_service(
    db: Session = Depends(get_db),
) -> BusinessService:

    repository = BusinessRepository(db)

    return BusinessService(repository)
