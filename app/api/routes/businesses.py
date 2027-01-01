
from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from pydantic import Field
from decimal import Decimal

from app.core.dependencies import (
    get_business_service,
    get_db,
)
from app.schemas.business import (
    BusinessCreate,
    BusinessResponse,
    BusinessUpdate,
)
from app.services.business_service import BusinessService


router = APIRouter(
    prefix="/businesses",
    tags=["Businesses"],
)


BusinessServiceDep = Annotated[
    BusinessService,
    Depends(get_business_service),
]


DatabaseSession = Annotated[
    Session,
    Depends(get_db),
]


@router.get(
    "/",
    response_model=list[BusinessResponse],
)
def get_businesses(
    service: BusinessServiceDep,
):

    return service.get_businesses()


@router.get(
    "/{business_id}",
    response_model=BusinessResponse,
)
def get_business(
    business_id: int,
    service: BusinessServiceDep,
):

    return service.get_business(business_id)


@router.post(
    "/",
    response_model=BusinessResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_business(
    payload: BusinessCreate,
    service: BusinessServiceDep,
):

    return service.create_business(
        payload.model_dump()
    )


@router.put(
    "/{business_id}",
    response_model=BusinessResponse,
)
def update_business(
    business_id: int,
    payload: BusinessUpdate,
    service: BusinessServiceDep,

):

    return service.update_business(
        business_id,
        payload.model_dump(exclude_unset=True),
    )


@router.delete("/{business_id}")
def delete_business(
    business_id: int,
    service: BusinessServiceDep,
):

    return service.delete_business(business_id)
