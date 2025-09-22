from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_user, get_workspace_member_service
from app.models.User import User
from app.schemas.workspace_member import (
    MemberAdd,
    MemberResponse,
    MemberRoleUpdate,
    MyRoleResponse,
)
from app.services.workspace_member_service import WorkspaceMemberService

router = APIRouter(
    prefix="/workspaces/{workspace_id}/members", tags=["workspace_members"]
)

CurrentUser = Annotated[User, Depends(get_current_user)]
MemberService = Annotated[WorkspaceMemberService, Depends(get_workspace_member_service)]


@router.post("/", response_model=MemberResponse)
async def add_member(
    workspace_id: int,
    member_data: MemberAdd,
    current_user: CurrentUser,
    service: MemberService,
) -> MemberResponse:
    return await service.add_member(workspace_id, member_data, current_user.id)


@router.get("/", response_model=list[MemberResponse])
async def list_members(
    workspace_id: int, current_user: CurrentUser, service: MemberService
) -> list[MemberResponse]:
    return await service.list_members(workspace_id, current_user.id)


@router.put("/{target_user_id}", response_model=MemberResponse)
async def update_member_role(
    workspace_id: int,
    target_user_id: int,
    role_data: MemberRoleUpdate,
    current_user: CurrentUser,
    service: MemberService,
) -> MemberResponse:
    return await service.update_member_role(
        workspace_id, target_user_id, role_data, current_user.id
    )


@router.delete("/{target_user_id}")
async def remove_member(
    workspace_id: int,
    target_user_id: int,
    current_user: CurrentUser,
    service: MemberService,
) -> MemberResponse:
    return await service.remove_member(workspace_id, target_user_id, current_user.id)


@router.get("/me", response_model=MyRoleResponse)
async def get_my_role(
    workspace_id: int, current_user: CurrentUser, service: MemberService
) -> MyRoleResponse:
    return await service.get_my_role(workspace_id, current_user.id)
