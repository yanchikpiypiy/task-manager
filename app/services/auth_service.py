from fastapi import HTTPException, status

from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.repositories.unit_of_work import UnitOfWork
from app.schemas.user import Token, UserCreate, UserResponse


class AuthService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def register_user(self, user_data: UserCreate) -> UserResponse:
        """Handle user registration logic"""
        async with self.uow:
            existing_email = await self.uow.users.get_by_email(user_data.email)
            if existing_email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered",
                )

            existing_username = await self.uow.users.get_by_username(user_data.username)
            if existing_username:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already taken",
                )
            user_dict = user_data.model_dump(exclude={"password"})
            user_dict["hashed_password"] = hash_password(user_data.password)

            new_user = await self.uow.users.create_one(user_dict)
            await self.uow.commit()

            return new_user

    async def authenticate_user(self, username: str, password: str) -> Token:
        """Handle user authentication and token generation"""
        async with self.uow:
            user = await self.uow.users.get_by_username(username)

            if not user or not verify_password(password, user.hashed_password):
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Incorrect username or password",
                    headers={"WWW-Authenticate": "Bearer"},
                )

            access_token = create_access_token(username=user.username, user_id=user.id)

            return Token(access_token=access_token, token_type="bearer")
