from pydantic import EmailStr
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.User import User

from .base_repository import BaseRepository


class UserRepository(BaseRepository):
    def __init__(self, session: AsyncSession, model: type[User] = User) -> None:
        super().__init__(session, model)

    async def get_by_email(self, email: str | EmailStr) -> User | None:
        """Get user by email address."""
        return await self.get_one(email=email)

    async def get_by_username(self, username: str) -> User | None:
        """Get user by username."""
        return await self.get_one(username=username)

    async def email_exists(self, email: str) -> bool:
        """Check if email already exists."""
        user = await self.get_by_email(email)
        return user is not None

    async def username_exists(self, username: str) -> bool:
        """Check if username already exists."""
        user = await self.get_by_username(username)
        return user is not None
