from abc import ABC, abstractmethod
from typing import Self

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.Project import Project
from app.models.Ticket import Ticket
from app.models.User import User
from app.models.Workspace import Workspace, WorkspaceMember
from app.repositories.project_repository import ProjectRepository
from app.repositories.ticket_repository import TicketRepository
from app.repositories.user_repository import UserRepository
from app.repositories.workspace_member_repository import WorkspaceMemberRepository
from app.repositories.workspace_repository import WorkspaceRepository


class AbstractUnitOfWork(ABC):
    users: UserRepository
    workspaces: WorkspaceRepository
    workspace_members: WorkspaceMemberRepository
    projects: ProjectRepository
    tickets: TicketRepository

    @abstractmethod
    async def commit(self) -> None:
        pass

    @abstractmethod
    async def rollback(self) -> None:
        pass


class UnitOfWork(AbstractUnitOfWork):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.users: UserRepository = UserRepository(self.session, model=User)
        self.workspaces: WorkspaceRepository = WorkspaceRepository(
            self.session, model=Workspace
        )
        self.workspace_members: WorkspaceMemberRepository = WorkspaceMemberRepository(
            self.session, model=WorkspaceMember
        )
        self.projects: ProjectRepository = ProjectRepository(
            self.session, model=Project
        )
        self.tickets: TicketRepository = TicketRepository(self.session, model=Ticket)

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        if exc_type:
            await self.rollback()
        else:
            await self.commit()
        await self.session.close()

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()

    async def close(self) -> None:
        await self.session.close()
