from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_user, get_ticket_service
from app.models.User import User
from app.schemas.ticket import TicketCreate, TicketResponse, TicketUpdate
from app.services.ticket_service import TicketService

router = APIRouter(prefix="/projects/{project_id}", tags=["tickets"])

CurrentUser = Annotated[User, Depends(get_current_user)]
TicketServiceDep = Annotated[TicketService, Depends(get_ticket_service)]


@router.post("/tickets", response_model=TicketResponse)
async def create_ticket(
    project_id: int,
    data: TicketCreate,
    current_user: CurrentUser,
    service: TicketServiceDep,
) -> TicketResponse:
    return await service.create_ticket(project_id, data, current_user.id)


@router.get("/tickets", response_model=list[TicketResponse])
async def get_project_tickets(
    project_id: int,
    current_user: CurrentUser,
    service: TicketServiceDep,
) -> list[TicketResponse]:
    return await service.get_project_tickets(project_id, current_user.id)


@router.get("/tickets/assigned-to-me", response_model=list[TicketResponse])
async def get_my_tickets_in_project(
    project_id: int,
    current_user: CurrentUser,
    service: TicketServiceDep,
) -> list[TicketResponse]:
    return await service.get_user_tickets_in_project(project_id, current_user.id)


@router.get("/tickets/{ticket_id}", response_model=TicketResponse)
async def get_ticket(
    project_id: int,
    ticket_id: int,
    current_user: CurrentUser,
    service: TicketServiceDep,
) -> TicketResponse:
    return await service.get_ticket(ticket_id, project_id, current_user.id)


@router.put("/tickets/{ticket_id}", response_model=TicketResponse)
async def update_ticket(
    project_id: int,
    ticket_id: int,
    data: TicketUpdate,
    current_user: CurrentUser,
    service: TicketServiceDep,
) -> TicketResponse:
    return await service.update_ticket(ticket_id, project_id, data, current_user.id)


@router.delete("/tickets/{ticket_id}", response_model=TicketResponse)
async def delete_ticket(
    project_id: int,
    ticket_id: int,
    current_user: CurrentUser,
    service: TicketServiceDep,
) -> TicketResponse:
    return await service.delete_ticket(ticket_id, project_id, current_user.id)
