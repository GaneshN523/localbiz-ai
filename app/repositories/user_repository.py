
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):

        statement = select(User).order_by(User.id)

        return list(self.db.scalars(statement).all())

    def get_by_id(self, user_id: int):

        return self.db.get(User, user_id)

    def create(self, data: dict):

        user = User(**data)

        self.db.add(user)

        self.db.commit()

        self.db.refresh(user)

        return user
