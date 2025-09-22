from sqlalchemy.ext.asyncio import AsyncSession

from app.models.Project import Project
from app.repositories.base_repository import BaseRepository


class ProjectRepository(BaseRepository):
    def __init__(self, session: AsyncSession, model: Project = Project) -> None:
        super().__init__(session, model)
