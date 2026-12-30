
from app.repositories.business_repository import BusinessRepository
from app.schemas.business import BusinessCreate


class BusinessService:

    def __init__(self, repository: BusinessRepository):
        self.repository = repository

    def get_businesses(self) -> list[dict]:
        return self.repository.get_all()

    def get_business(self, business_id: int) -> dict | None:
        return self.repository.get_by_id(business_id)

    def create_business(self, data: BusinessCreate) -> dict:
        return self.repository.create(data)

    def get_business_count(self) -> int:
        return self.repository.count()
