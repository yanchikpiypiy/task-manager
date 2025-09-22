from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.Workspace import WorkspaceMember

from .base_repository import BaseRepository


class WorkspaceMemberRepository(BaseRepository):
    def __init__(
        self, session: AsyncSession, model: type[WorkspaceMember] = WorkspaceMember
    ) -> None:
        super().__init__(session, model)

    async def list_members(
        self, workspace_id: int, skip: int = 1, limit: int = 20
    ) -> Sequence[WorkspaceMember]:
        offset = (skip - 1) * limit
        stmt = (
            select(self.model)
            .where(self.model.workspace_id == workspace_id)
            .options(selectinload(self.model.user))
            .offset(offset)
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()
