from app.models.enums import WorkspaceRole
from app.models.Workspace import Workspace
from app.repositories.unit_of_work import UnitOfWork
from app.schemas.workspace import WorkspaceCreate, WorkspaceResponse, WorkspaceUpdate


class WorkspaceService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def _check_workspace_permissions(
        self, workspace_id: int, user_id: int
    ) -> Workspace:
        """Check if user has permissions to modify workspace"""
        workspace = await self.uow.workspaces.get_one(id=workspace_id)
        if not workspace:
            raise ValueError("Workspace not found")
        if workspace.owner_id == user_id:
            return workspace
        member = await self.uow.workspace_members.get_one(
            workspace_id=workspace_id, user_id=user_id
        )
        if not member or member.role != WorkspaceRole.ADMIN:
            raise PermissionError(
                "You do not have permission to update this workspace."
            )
        return workspace

    async def _check_ownership_permissions(
        self, workspace_id: int, user_id: int
    ) -> Workspace:
        """Check if user owns the workspace"""
        workspace = await self.uow.workspaces.get_one(id=workspace_id)
        if not workspace:
            raise ValueError("Workspace not found")
        if workspace.owner_id != user_id:
            raise PermissionError(
                "You do not have permission to delete this workspace."
            )
        return workspace

    async def create_workspace(
        self, data: WorkspaceCreate, owner_id: int
    ) -> WorkspaceResponse:
        async with self.uow:
            workspace_data = data.model_dump()
            workspace_data["owner_id"] = owner_id
            workspace = await self.uow.workspaces.create_one(workspace_data)
            await self.uow.workspace_members.create_one(
                {
                    "workspace_id": workspace.id,
                    "user_id": owner_id,
                    "role": WorkspaceRole.OWNER.value,
                }
            )
            return WorkspaceResponse.model_validate(workspace)

    async def get_workspace(self, workspace_id: int) -> WorkspaceResponse:
        async with self.uow:
            workspace = await self.uow.workspaces.get_one(id=workspace_id)
            if not workspace:
                raise ValueError("Workspace not found")
            return WorkspaceResponse.model_validate(workspace)

    async def get_user_workspaces(self, user_id: int) -> list[WorkspaceResponse]:
        async with self.uow:
            workspaces = await self.uow.workspaces.get_workspaces_for_user(user_id)
            return [WorkspaceResponse.model_validate(ws) for ws in workspaces]

    async def update_workspace(
        self, workspace_id: int, data: WorkspaceUpdate, user_id: int
    ) -> WorkspaceResponse:
        async with self.uow:
            workspace = await self._check_workspace_permissions(workspace_id, user_id)

            update_fields = data.model_dump(exclude_unset=True)
            if not update_fields:
                return WorkspaceResponse.model_validate(workspace)

            updated_workspace = await self.uow.workspaces.update_one(
                workspace_id, update_fields
            )
            if not updated_workspace:
                raise ValueError("Failed to update workspace")
            return WorkspaceResponse.model_validate(updated_workspace)

    async def delete_workspace(
        self, workspace_id: int, user_id: int
    ) -> WorkspaceResponse:
        async with self.uow:
            workspace = await self._check_ownership_permissions(workspace_id, user_id)

            await self.uow.workspaces.delete_one(workspace_id)
            return WorkspaceResponse.model_validate(workspace)
