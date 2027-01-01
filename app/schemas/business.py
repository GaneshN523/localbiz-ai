
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal


class BusinessCreate(BaseModel):

    owner_id: int = Field(gt=0)

    name: str = Field(
        min_length=2,
        max_length=150,
    )

    city: str = Field(
        min_length=2,
        max_length=100,
    )

    category: str = Field(
        min_length=2,
        max_length=100,
    )

    description: str | None = None


class BusinessUpdate(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150,
    )

    city: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    category: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    price: Decimal = Field(
        default=None,
        ge=0,
        max_digits=10,
        decimal_places=2,
    )

    description: str | None = None


class BusinessResponse(BaseModel):

    id: int

    owner_id: int 

    name: str

    city: str

    category: str

    description: str | None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )
