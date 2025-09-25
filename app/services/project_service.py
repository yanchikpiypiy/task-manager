from app.repositories.unit_of_work import UnitOfWork
from app.schemas.project import ProjectCreate, ProjectResponse, ProjectUpdate


class ProjectService:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def _check_workspace_member(self, workspace_id: int, user_id: int):
        """Check if user is a member of the workspace"""
        member = await self.uow.workspace_members.get_one(
            workspace_id=workspace_id, user_id=user_id
        )
        if not member:
            raise ValueError("You are not a member of this workspace")

    async def create_project(
        self, workspace_id: int, project_data: ProjectCreate, user_id: int
    ) -> ProjectResponse:
        async with self.uow:
            await self._check_workspace_member(workspace_id, user_id)

            data = project_data.model_dump()
            data["workspace_id"] = workspace_id
            project = await self.uow.projects.create_one(data)
            return ProjectResponse.model_validate(project)

    async def get_project(
        self, project_id: int, workspace_id: int, user_id: int
    ) -> ProjectResponse:
        async with self.uow:
            await self._check_workspace_member(workspace_id, user_id)

            project = await self.uow.projects.get_one(
                id=project_id, workspace_id=workspace_id
            )
            if not project:
                raise ValueError("Project not found")
            return ProjectResponse.model_validate(project)

    async def get_workspace_projects(
        self, workspace_id: int, user_id: int
    ) -> list[ProjectResponse]:
        async with self.uow:
            await self._check_workspace_member(workspace_id, user_id)

            projects = await self.uow.projects.get_many(workspace_id=workspace_id)
            return [ProjectResponse.model_validate(project) for project in projects]

    async def update_project(
        self,
        project_id: int,
        project_data: ProjectUpdate,
        workspace_id: int,
        user_id: int,
    ) -> ProjectResponse:
        async with self.uow:
            await self._check_workspace_member(workspace_id, user_id)

            update_fields = project_data.model_dump(exclude_unset=True)
            if not update_fields:
                project = await self.uow.projects.get_one(
                    id=project_id, workspace_id=workspace_id
                )
                if not project:
                    raise ValueError("Project not found")
                return ProjectResponse.model_validate(project)

            updated_project = await self.uow.projects.update_one(
                project_id, update_fields
            )
            if not updated_project:
                raise ValueError("Failed to update project")
            return ProjectResponse.model_validate(updated_project)

    async def delete_project(
        self, project_id: int, workspace_id: int, user_id: int
    ) -> ProjectResponse:
        async with self.uow:
            await self._check_workspace_member(workspace_id, user_id)

            deleted_project = await self.uow.projects.delete_one(project_id)
            return ProjectResponse.model_validate(deleted_project)
