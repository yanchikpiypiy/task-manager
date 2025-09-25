from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_user, get_user_service
from app.schemas.user import UserResponse, UserUpdate
from app.services.user_service import UserService

router = APIRouter(prefix="/user", tags=["user"])


@router.get("/me", response_model=UserResponse)
async def read_current_user(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
) -> UserResponse:
    return current_user


@router.patch("/me", response_model=UserResponse)
async def update_current_user(
    user_update: UserUpdate,
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    user_service: Annotated[UserService, Depends(get_user_service)],
) -> UserResponse:
    return await user_service.patch_user(current_user.id, user_update)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(
    user_id: int,
    user_service: Annotated[UserService, Depends(get_user_service)],
) -> UserResponse:
    return await user_service.get_user(user_id)


@router.get("/", response_model=list[UserResponse])
async def get_all_users(
    user_service: Annotated[UserService, Depends(get_user_service)],
) -> list[UserResponse]:
    return await user_service.get_all_users()
