from datetime import datetime

from pydantic import BaseModel

from app.models.enums import WorkspaceStatus


class WorkspaceCreate(BaseModel):
    name: str
    description: str | None


class WorkspaceUpdate(BaseModel):
    name: str | None
    description: str | None


class WorkspaceResponse(BaseModel):
    id: int
    name: str
    description: str | None
    owner_id: int
    status: WorkspaceStatus
    created_date: datetime | None
    updated_date: datetime | None

    model_config = {"from_attributes": True}
