
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):

    business_id: int = Field(
        gt=0,
    )

    name: str = Field(
        min_length=2,
        max_length=150,
    )

    price: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2,
    )

    description: str | None = None


class ProductUpdate(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150,
    )

    price: Decimal | None = Field(
        default=None,
        ge=0,
        max_digits=10,
        decimal_places=2,
    )

    description: str | None = None


class ProductResponse(BaseModel):

    id: int

    business_id: int

    name: str

    price: Decimal

    description: str | None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )
