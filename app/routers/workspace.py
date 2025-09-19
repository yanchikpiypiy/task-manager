from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_user, get_workspace_service
from app.models.User import User
from app.schemas.workspace import WorkspaceCreate, WorkspaceResponse, WorkspaceUpdate
from app.services.workspace_service import WorkspaceService

router = APIRouter(prefix="/workspaces", tags=["workspaces"])

CurrentUser = Annotated[User, Depends(get_current_user)]
WorkspaceSvc = Annotated[WorkspaceService, Depends(get_workspace_service)]


@router.post("/", response_model=WorkspaceResponse)
async def create_workspace(
    data: WorkspaceCreate, current_user: CurrentUser, service: WorkspaceSvc
) -> WorkspaceResponse:
    return await service.create_workspace(data, owner_id=current_user.id)


@router.get("/", response_model=list[WorkspaceResponse])
async def list_workspaces(
    current_user: CurrentUser, service: WorkspaceSvc
) -> list[WorkspaceResponse]:
    return await service.get_user_workspaces(current_user.id)


@router.get("/{workspace_id}", response_model=WorkspaceResponse)
async def get_workspace(workspace_id: int, service: WorkspaceSvc) -> WorkspaceResponse:
    return await service.get_workspace(workspace_id)


@router.put("/{workspace_id}", response_model=WorkspaceResponse)
async def update_workspace(
    workspace_id: int,
    data: WorkspaceUpdate,
    current_user: CurrentUser,
    service: WorkspaceSvc,
) -> WorkspaceResponse:
    return await service.update_workspace(workspace_id, data, current_user.id)


@router.delete("/{workspace_id}")
async def delete_workspace(
    workspace_id: int, current_user: CurrentUser, service: WorkspaceSvc
) -> WorkspaceResponse:
    return await service.delete_workspace(workspace_id, current_user.id)
