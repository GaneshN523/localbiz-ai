
from fastapi import HTTPException, status

from app.models.business import Business
from app.repositories.business_repository import BusinessRepository


class BusinessService:

    def __init__(self, repository: BusinessRepository):
        self.repository = repository

    def get_businesses(self):

        return self.repository.get_all()

    def get_business_count(self):

        return self.repository.get_count()

    def get_business(self, business_id: int) -> Business:

        business = self.repository.get_by_id(business_id)

        if business is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Business not found",
            )

        return business

    def create_business(self, data: dict):

        return self.repository.create(data)

    def update_business(
        self,
        business_id: int,
        data: dict,
    ):

        business = self.get_business(business_id)

        return self.repository.update(
            business,
            data,
        )

    def delete_business(self, business_id: int):

        business = self.get_business(business_id)

        self.repository.delete(business)

        return {
            "message": "Business deleted successfully"
        }
