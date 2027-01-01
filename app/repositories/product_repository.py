
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import Product


class ProductRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):

        statement = select(Product).order_by(Product.id)

        return list(self.db.scalars(statement).all())

    def get_by_id(self, product_id: int):

        return self.db.get(Product, product_id)

    def create(self, data: dict):

        product = Product(**data)

        self.db.add(product)

        self.db.commit()

        self.db.refresh(product)

        return product

    def update(self, product: Product, data: dict):

        for key, value in data.items():
            setattr(product, key, value)

        self.db.commit()

        self.db.refresh(product)

        return product

    def delete(self, product: Product):

        self.db.delete(product)

        self.db.commit()
