from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.user import UserResponse, UserCreate
from app.repositories.unit_of_work import UnitOfWork
from app.db.connection import get_async_session

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def create_me(
    session: AsyncSession = Depends(get_async_session),
):
    async with UnitOfWork(session) as uow:
        user_data = {
            "username": "johndoe",
            "email": "johndoe@example.com",
            "hashed_password": "SecurePass123!",  # You must hash manually
        }

        # Create the user (assumes your repository expects a dict)
        user = await uow.users.create_one(user_data)

        return user
