from sqlalchemy.ext.asyncio import AsyncSession
from .base_repository import BaseRepository
from app.core.security import hash_password


class UserRepository(BaseRepository):
    def __init__(self, session: AsyncSession, model: type) -> None:
        super().__init__(session, model)

    async def create_one(self, data: dict[str, Any]) -> User:
        if "password" in data:
            # Replace plain password with hashed_password and remove 'password'
            data["hashed_password"] = hash_password(data.pop("password"))
        return await super().create_one(data)

    async def get_by_email(self, email: str):
        return await self.get_one(email=email)

    async def get_by_username(self, username: str):
        return await self.get_one(username=username)
