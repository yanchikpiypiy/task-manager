from app.repositories.unit_of_work import UnitOfWork
from app.schemas.user import UserResponse, UserUpdate


class UserService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def get_user(self, user_id: int) -> UserResponse | None:
        async with self.uow:
            user = await self.uow.users.get_one(id=user_id)
            if not user:
                return None
            return user

    async def patch_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        update_fields = user_data.model_dump(exclude_unset=True)
        if not update_fields:
            return await self.get_user(user_id)

        async with self.uow:
            user = await self.uow.users.update_one(user_id, data=update_fields)
            if not user:
                raise ValueError("User not found")
            return UserResponse.model_validate(user)
