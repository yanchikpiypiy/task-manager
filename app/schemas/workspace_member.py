from datetime import datetime

from pydantic import BaseModel

from app.models.enums import WorkspaceRole
from app.schemas.user import UserResponse


class MemberAdd(BaseModel):
    user_id: int
    role: WorkspaceRole = WorkspaceRole.MEMBER


class MemberRoleUpdate(BaseModel):
    role: WorkspaceRole


class MemberResponse(BaseModel):
    id: int
    user_id: int
    role: WorkspaceRole
    user: UserResponse | None = None
    created_date: datetime | None
    updated_date: datetime | None

    model_config = {"from_attributes": True}


class MyRoleResponse(BaseModel):
    role: WorkspaceRole
    workspace_id: int
