from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enums import WorkspaceStatus
from app.models.Workspace import Workspace, WorkspaceMember

from .base_repository import BaseRepository


class WorkspaceRepository(BaseRepository):
    def __init__(
        self, session: AsyncSession, model: type[Workspace] = Workspace
    ) -> None:
        super().__init__(session, model)

    async def get_workspaces_for_user(self, user_id: int) -> Sequence[Workspace]:
        query = (
            select(Workspace)
            .outerjoin(WorkspaceMember)
            .where(
                (Workspace.owner_id == user_id) | (WorkspaceMember.user_id == user_id),
                Workspace.status == WorkspaceStatus.ACTIVE,
            )
            .distinct()
        )
        result = await self.session.execute(query)
        return result.scalars().all()
