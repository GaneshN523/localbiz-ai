
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.security import hash_password
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserResponse


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


DatabaseSession = Annotated[
    Session,
    Depends(get_db),
]


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    payload: UserCreate,
    db: DatabaseSession,
):

    repository = UserRepository(db)

    data = payload.model_dump(exclude={"password"})

    data["password_hash"] = hash_password(
        payload.password
    )

    try:
        return repository.create(data)

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email address already registered",
        )


@router.get(
    "/",
    response_model=list[UserResponse],
)
def get_users(db: DatabaseSession):

    return UserRepository(db).get_all()


@router.get(
    "/{user_id}",
    response_model=UserResponse,
)
def get_user(
    user_id: int,
    db: DatabaseSession,
):

    user = UserRepository(db).get_by_id(user_id)

    if user is None:

        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    return user
