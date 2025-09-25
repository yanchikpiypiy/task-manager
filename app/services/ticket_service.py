from app.repositories.unit_of_work import UnitOfWork
from app.schemas.ticket import TicketCreate, TicketResponse, TicketUpdate


class TicketService:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def _check_project_access(self, project_id: int, user_id: int):
        """Check if user has access to project via workspace membership"""
        project = await self.uow.projects.get_one(id=project_id)
        if not project:
            raise ValueError("Project not found")

        member = await self.uow.workspace_members.get_one(
            workspace_id=project.workspace_id, user_id=user_id
        )
        if not member:
            raise ValueError("You are not a member of this workspace")

        return project

    async def create_ticket(
        self, project_id: int, ticket_data: TicketCreate, user_id: int
    ) -> TicketResponse:
        async with self.uow:
            await self._check_project_access(project_id, user_id)

            data = ticket_data.model_dump()
            data.update(
                {
                    "project_id": project_id,
                    "created_by": user_id,
                }
            )

            if data.get("assigned_to") is None:
                data["assigned_to"] = user_id

            ticket = await self.uow.tickets.create_one(data)
            return TicketResponse.model_validate(ticket)

    async def get_ticket(
        self, ticket_id: int, project_id: int, user_id: int
    ) -> TicketResponse:
        async with self.uow:
            await self._check_project_access(project_id, user_id)
            ticket = await self.uow.tickets.get_one(id=ticket_id)
            if not ticket:
                raise ValueError("Ticket not found")

            return TicketResponse.model_validate(ticket)

    async def get_project_tickets(
        self, project_id: int, user_id: int
    ) -> list[TicketResponse]:
        async with self.uow:
            await self._check_project_access(project_id, user_id)
            tickets = await self.uow.tickets.get_many(project_id=project_id, limit=1000)
            return [TicketResponse.model_validate(ticket) for ticket in tickets]

    async def get_user_tickets_in_project(
        self, project_id: int, user_id: int
    ) -> list[TicketResponse]:
        async with self.uow:
            await self._check_project_access(project_id, user_id)
            tickets = await self.uow.tickets.get_many(
                project_id=project_id, assigned_to=user_id, limit=1000
            )
            return [TicketResponse.model_validate(ticket) for ticket in tickets]

    async def update_ticket(
        self, ticket_id: int, project_id: int, ticket_data: TicketUpdate, user_id: int
    ) -> TicketResponse:

        async with self.uow:

            await self._check_project_access(project_id, user_id)
            update_fields = ticket_data.model_dump(exclude_unset=True)
            if not update_fields:
                ticket = await self.uow.tickets.get_one(id=ticket_id)
                if not ticket:
                    raise ValueError("Ticket not found")
                return TicketResponse.model_validate(ticket)

            updated_ticket = await self.uow.tickets.update_one(ticket_id, update_fields)
            return TicketResponse.model_validate(updated_ticket)

    async def delete_ticket(
        self, ticket_id: int, project_id: int, user_id: int
    ) -> TicketResponse:
        async with self.uow:

            await self._check_project_access(project_id, user_id)

            deleted_ticket = await self.uow.tickets.delete_one(ticket_id)
            if not deleted_ticket:
                raise ValueError("Ticket not found")
            return TicketResponse.model_validate(deleted_ticket)
