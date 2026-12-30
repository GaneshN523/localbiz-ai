
from functools import lru_cache

from app.repositories.business_repository import BusinessRepository
from app.services.business_service import BusinessService


@lru_cache
def get_business_repository() -> BusinessRepository:
    return BusinessRepository()


def get_business_service() -> BusinessService:
    repository = get_business_repository()

    return BusinessService(repository)
