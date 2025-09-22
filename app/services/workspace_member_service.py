from app.models.enums import WorkspaceRole
from app.models.Workspace import Workspace, WorkspaceMember
from app.repositories.unit_of_work import UnitOfWork
from app.schemas.user import UserResponse
from app.schemas.workspace_member import (
    MemberAdd,
    MemberResponse,
    MemberRoleUpdate,
    MyRoleResponse,
)


class WorkspaceMemberService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def _get_member_or_raise(
        self, workspace_id: int, user_id: int, error_message: str | None = None
    ) -> WorkspaceMember:
        member = await self.uow.workspace_members.get_one(
            workspace_id=workspace_id, user_id=user_id
        )
        if not member:
            raise ValueError(
                error_message
                or f"User {user_id} is not a member of workspace {workspace_id}"
            )
        return member

    async def _check_actor_permissions(
        self, workspace_id: int, actor_id: int, required_roles: list[WorkspaceRole]
    ) -> WorkspaceMember:
        actor = await self._get_member_or_raise(
            workspace_id, actor_id, "Actor is not a member of this workspace"
        )
        if actor.role not in required_roles:
            role_names = [role.value for role in required_roles]
            raise PermissionError(
                f"Only {' or '.join(role_names).lower()} can perform this action"
            )
        return actor

    async def _get_workspace_or_raise(self, workspace_id: int) -> Workspace:
        workspace = await self.uow.workspaces.get_one(id=workspace_id)
        if not workspace:
            raise ValueError("Workspace not found")
        return workspace

    def _prevent_owner_modification(self, workspace: Workspace, target_user_id: int):
        if workspace.owner_id == target_user_id:
            raise ValueError("Cannot modify or remove workspace owner")

    def _to_member_response(self, member: WorkspaceMember) -> MemberResponse:
        """Flatten user info into the member response"""
        return MemberResponse(
            id=member.id,
            user_id=member.user_id,
            username=member.user.username if member.user else None,
            email=member.user.email if member.user else None,
            role=member.role,
            created_date=member.created_date,
            updated_date=member.updated_date,
        )

    async def add_member(
        self, workspace_id: int, member_data: MemberAdd, actor_id: int
    ) -> MemberResponse:
        async with self.uow:
            await self._check_actor_permissions(
                workspace_id, actor_id, [WorkspaceRole.OWNER, WorkspaceRole.ADMIN]
            )

            user = await self.uow.users.get_one(id=member_data.user_id)
            if not user:
                raise ValueError("User not found")

            existing_member = await self.uow.workspace_members.get_one(
                workspace_id=workspace_id, user_id=member_data.user_id
            )
            if existing_member:
                raise ValueError("User is already a member of this workspace")

            new_member = await self.uow.workspace_members.create_one(
                {
                    "workspace_id": workspace_id,
                    "user_id": member_data.user_id,
                    "role": member_data.role.value,
                }
            )
            return await self._to_member_response(new_member)

    async def list_members(
        self, workspace_id: int, actor_id: int
    ) -> list[MemberResponse]:
        async with self.uow:
            await self._get_member_or_raise(
                workspace_id, actor_id, "Only members can view workspace members"
            )
            members = await self.uow.workspace_members.list_members(workspace_id)
            return [self._to_member_response(m) for m in members]

    async def update_member_role(
        self,
        workspace_id: int,
        target_user_id: int,
        role_data: MemberRoleUpdate,
        actor_id: int,
    ) -> MemberResponse:
        async with self.uow:
            workspace = await self._get_workspace_or_raise(workspace_id)
            if workspace.owner_id != actor_id:
                raise PermissionError("Only workspace owner can perform this action")
            self._prevent_owner_modification(workspace, target_user_id)

            member = await self._get_member_or_raise(
                workspace_id,
                target_user_id,
                "Target user is not a member of this workspace",
            )
            updated_member = await self.uow.workspace_members.update_one(
                member.id, {"role": role_data.role.value}
            )
            return await self._to_member_response(updated_member)

    async def remove_member(
        self, workspace_id: int, target_user_id: int, actor_id: int
    ) -> MemberResponse:
        async with self.uow:
            await self._check_actor_permissions(
                workspace_id, actor_id, [WorkspaceRole.OWNER, WorkspaceRole.ADMIN]
            )

            workspace = await self._get_workspace_or_raise(workspace_id)
            self._prevent_owner_modification(workspace, target_user_id)

            member = await self._get_member_or_raise(
                workspace_id,
                target_user_id,
                "Target user is not a member of this workspace",
            )

            member_response = await self._to_member_response(member)
            await self.uow.workspace_members.delete_one(member.id)
            return member_response

    async def get_my_role(self, workspace_id: int, user_id: int) -> MyRoleResponse:
        async with self.uow:
            member = await self._get_member_or_raise(
                workspace_id, user_id, "You are not a member of this workspace"
            )
            return MyRoleResponse(role=member.role, workspace_id=workspace_id)
