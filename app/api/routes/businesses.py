
from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_business_service
from app.schemas.business import BusinessCreate, BusinessResponse
from app.services.business_service import BusinessService


router = APIRouter(prefix="/businesses", tags=["Businesses"])


@router.get("/", response_model=list[BusinessResponse])
def get_businesses(
    service: BusinessService = Depends(get_business_service)
):
    return service.get_businesses()


@router.get("/{business_id}", response_model=BusinessResponse)
def get_business(
    business_id: int,
    service: BusinessService = Depends(get_business_service)
):
    business = service.get_business(business_id)

    if business is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Business not found"
        )

    return business


@router.post(
    "/",
    response_model=BusinessResponse,
    status_code=status.HTTP_201_CREATED
)
def create_business(
    data: BusinessCreate,
    service: BusinessService = Depends(get_business_service)
):
    return service.create_business(data)
