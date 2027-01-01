
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.business import Business


class BusinessRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Business]:

        statement = (
            select(Business)
            .order_by(Business.id)
            .offset(skip)
            .limit(limit)
        )

        return list(self.db.scalars(statement).all())

    def get_by_id(self, business_id: int) -> Business | None:

        return self.db.get(Business, business_id)

    def get_count(self) -> int:

        from sqlalchemy import func

        statement = select(func.count()).select_from(Business)

        return self.db.scalar(statement) or 0

    def create(self, data: dict) -> Business:

        business = Business(**data)

        self.db.add(business)

        self.db.commit()

        self.db.refresh(business)

        return business

    def update(
        self,
        business: Business,
        data: dict,
    ) -> Business:

        for key, value in data.items():
            setattr(business, key, value)

        self.db.commit()

        self.db.refresh(business)

        return business

    def delete(self, business: Business) -> None:

        self.db.delete(business)

        self.db.commit()
