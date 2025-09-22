from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_access_token
from app.db.connection import get_async_session
from app.models.User import User
from app.repositories.unit_of_work import UnitOfWork
from app.services.auth_service import AuthService
from app.services.project_service import ProjectService
from app.services.ticket_service import TicketService
from app.services.user_service import UserService
from app.services.workspace_member_service import WorkspaceMemberService
from app.services.workspace_service import WorkspaceService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")


async def get_uow(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> UnitOfWork:
    return UnitOfWork(session)


async def get_auth_service(uow: Annotated[UnitOfWork, Depends(get_uow)]) -> AuthService:
    return AuthService(uow)


async def get_user_service(uow: Annotated[UnitOfWork, Depends(get_uow)]) -> UserService:
    return UserService(uow)


async def get_workspace_service(
    uow: Annotated[UnitOfWork, Depends(get_uow)],
) -> WorkspaceService:
    return WorkspaceService(uow)


async def get_workspace_member_service(
    uow: Annotated[UnitOfWork, Depends(get_uow)],
) -> WorkspaceMemberService:
    return WorkspaceMemberService(uow)


async def get_project_service(
    uow: Annotated[UnitOfWork, Depends(get_uow)],
) -> ProjectService:
    return ProjectService(uow)


async def get_ticket_service(
    uow: Annotated[UnitOfWork, Depends(get_uow)],
) -> TicketService:
    return TicketService(uow)


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    uow: Annotated[UnitOfWork, Depends(get_uow)],
) -> User:
    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
            )
    except Exception as err:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        ) from err

    async with uow:
        user = await uow.users.get_one(id=int(user_id))
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found"
            )
        return user
