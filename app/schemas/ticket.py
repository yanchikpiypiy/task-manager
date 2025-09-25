from datetime import datetime

from pydantic import BaseModel

from app.models.enums import TicketPriority, TicketStatus, TicketType


class TicketCreate(BaseModel):
    title: str
    description: str | None = None
    priority: TicketPriority = TicketPriority.MEDIUM
    ticket_type: TicketType = TicketType.TASK
    assigned_to: int | None = None


class TicketUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TicketStatus | None = None
    priority: TicketPriority | None = None
    ticket_type: TicketType | None = None
    assigned_to: int | None = None


class TicketResponse(BaseModel):
    id: int
    project_id: int
    title: str
    description: str | None
    status: TicketStatus
    priority: TicketPriority
    ticket_type: TicketType
    assigned_to: int | None
    created_by: int
    created_date: datetime | None
    updated_date: datetime | None

    model_config = {"from_attributes": True}
