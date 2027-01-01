
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.models.product import Product
from app.models.business import Business
from app.repositories.product_repository import ProductRepository
from app.schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate,
)


router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


DatabaseSession = Annotated[
    Session,
    Depends(get_db),
]


@router.get(
    "/",
    response_model=list[ProductResponse],
)
def get_products(db: DatabaseSession):

    return ProductRepository(db).get_all()


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
)
def get_product(
    product_id: int,
    db: DatabaseSession,
):

    product = ProductRepository(db).get_by_id(product_id)

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return product


@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    payload: ProductCreate,
    db: DatabaseSession,
):

    repository = ProductRepository(db)

    data = payload.model_dump()

    if db.get(Business, data["business_id"]) is None:

        raise HTTPException(
            status_code=404,
            detail="Business not found",
        )

    return repository.create(data)


@router.patch(
    "/{product_id}",
    response_model=ProductResponse,
)
def update_product(
    product_id: int,
    payload: ProductUpdate,
    db: DatabaseSession,
):

    repository = ProductRepository(db)

    product = repository.get_by_id(product_id)

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return repository.update(
        product,
        payload.model_dump(exclude_unset=True),
    )


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: DatabaseSession,
):

    repository = ProductRepository(db)

    product = repository.get_by_id(product_id)

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    repository.delete(product)

    return {
        "message": "Product deleted successfully"
    }
