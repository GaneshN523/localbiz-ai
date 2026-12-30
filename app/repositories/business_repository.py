
from app.schemas.business import BusinessCreate


class BusinessRepository:

    def __init__(self):
        self._businesses = [
            {
                "id": 1,
                "name": "Sangli Food House",
                "city": "Sangli",
                "category": "Restaurant",
                "description": "Local food and dining."
            },
            {
                "id": 2,
                "name": "Miraj Digital Store",
                "city": "Miraj",
                "category": "Electronics",
                "description": "Electronics and accessories."
            },
            {
                "id": 3,
                "name": "Kolhapur Fashion Hub",
                "city": "Kolhapur",
                "category": "Retail",
                "description": "Fashion and clothing."
            }
        ]

        self._next_id = 4

    def get_all(self) -> list[dict]:
        return list(self._businesses)

    def get_by_id(self, business_id: int) -> dict | None:
        for business in self._businesses:
            if business["id"] == business_id:
                return business

        return None

    def create(self, data: BusinessCreate) -> dict:
        business = {
            "id": self._next_id,
            **data.model_dump()
        }

        self._businesses.append(business)
        self._next_id += 1

        return business

    def count(self) -> int:
        return len(self._businesses)
