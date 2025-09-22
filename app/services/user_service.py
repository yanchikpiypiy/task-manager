from fastapi import HTTPException, status

from app.core.security import hash_password
from app.repositories.unit_of_work import UnitOfWork
from app.schemas.user import UserResponse, UserUpdate


class UserService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def get_user(self, user_id: int) -> UserResponse:
        async with self.uow:
            user = await self.uow.users.get_one(id=user_id)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
                )
            return UserResponse.model_validate(user)

    async def get_all_users(self) -> list[UserResponse]:
        async with self.uow:
            users = await self.uow.users.get_many()
            return [UserResponse.model_validate(u) for u in users]

    async def patch_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        update_fields = user_data.model_dump(exclude_unset=True)
        if not update_fields:
            return await self.get_user(user_id)

        if "password" in update_fields:
            update_fields["hashed_password"] = hash_password(
                update_fields.pop("password")
            )

        async with self.uow:
            user = await self.uow.users.get_one(id=user_id)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
                )

            if "email" in update_fields and update_fields["email"] != user.email:
                conflict_email = await self.uow.users.get_one(
                    email=update_fields["email"]
                )
                if conflict_email and conflict_email.id != user_id:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Email already in use",
                    )

            if (
                "username" in update_fields
                and update_fields["username"] != user.username
            ):
                conflict_username = await self.uow.users.get_one(
                    username=update_fields["username"]
                )
                if conflict_username and conflict_username.id != user_id:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Username already taken",
                    )

            updated_user = await self.uow.users.update_one(user_id, data=update_fields)
            await self.uow.commit()
            return UserResponse.model_validate(updated_user)
