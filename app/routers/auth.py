from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.core.dependencies import get_uow
from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.repositories.unit_of_work import UnitOfWork
from app.schemas.user import Token, UserCreate, UserResponse

router = APIRouter()


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
async def register_user(
    user: UserCreate, uow: Annotated[UnitOfWork, Depends(get_uow)]
) -> UserResponse:
    async with uow:
        # Check duplicates
        if await uow.users.get_by_email(user.email):
            raise HTTPException(status_code=400, detail="Email already registered")
        if await uow.users.get_by_username(user.username):
            raise HTTPException(status_code=400, detail="Username already taken")

        # Hash the password before storing
        user_data = user.model_dump()
        user_data["hashed_password"] = hash_password(user.password)
        user_data.pop("password", None)  # Remove the plain password from data

        new_user = await uow.users.create_one(user_data)
        return new_user


@router.post("/token", response_model=Token)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    uow: Annotated[UnitOfWork, Depends(get_uow)],
) -> Token:
    async with uow:
        user = await uow.users.get_by_username(form_data.username)

        if not user or not verify_password(form_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
            )

        access_token = create_access_token(username=user.username, user_id=user.id)
        return {"access_token": access_token, "token_type": "bearer"}
