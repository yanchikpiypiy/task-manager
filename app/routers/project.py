from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_user, get_project_service
from app.models.User import User
from app.schemas.project import (
    ProjectCreate,
    ProjectResponse,
    ProjectUpdate,
)
from app.services.project_service import ProjectService

router = APIRouter(prefix="/workspaces/{workspace_id}/projects", tags=["projects"])

CurrentUser = Annotated[User, Depends(get_current_user)]
ProjectServiceDep = Annotated[ProjectService, Depends(get_project_service)]


@router.post("/", response_model=ProjectResponse)
async def create_project(
    workspace_id: int,
    project_data: ProjectCreate,
    current_user: CurrentUser,
    service: ProjectServiceDep,
) -> ProjectResponse:
    return await service.create_project(workspace_id, project_data, current_user.id)


@router.get("/", response_model=list[ProjectResponse])
async def list_projects(
    workspace_id: int,
    current_user: CurrentUser,
    service: ProjectServiceDep,
) -> list[ProjectResponse]:
    return await service.get_workspace_projects(workspace_id, current_user.id)


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(
    workspace_id: int,
    project_id: int,
    current_user: CurrentUser,
    service: ProjectServiceDep,
) -> ProjectResponse:
    return await service.get_project(project_id, workspace_id, current_user.id)


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(
    workspace_id: int,
    project_id: int,
    project_data: ProjectUpdate,
    current_user: CurrentUser,
    service: ProjectServiceDep,
) -> ProjectResponse:
    return await service.update_project(
        project_id, project_data, workspace_id, current_user.id
    )


@router.delete("/{project_id}", response_model=ProjectResponse)
async def delete_project(
    workspace_id: int,
    project_id: int,
    current_user: CurrentUser,
    service: ProjectServiceDep,
) -> ProjectResponse:
    return await service.delete_project(project_id, workspace_id, current_user.id)
