from sqlalchemy import Column, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.models.Base import BaseModel
from app.models.enums import WorkspaceRole, WorkspaceStatus


class Workspace(BaseModel):
    __tablename__ = "workspaces"

    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(
        Enum(WorkspaceStatus), default=WorkspaceStatus.ACTIVE, nullable=False
    )
    projects = relationship(
        "Project", back_populates="workspace", cascade="all, delete-orphan"
    )
    owner = relationship("User", foreign_keys=[owner_id])
    members = relationship("WorkspaceMember", back_populates="workspace")


class WorkspaceMember(BaseModel):
    __tablename__ = "workspace_members"

    workspace_id = Column(Integer, ForeignKey("workspaces.id", ondelete="CASCADE"))
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    role = Column(Enum(WorkspaceRole), default=WorkspaceRole.MEMBER, nullable=False)
    workspace = relationship("Workspace", back_populates="members")
    user = relationship("User", back_populates="workspaces")
