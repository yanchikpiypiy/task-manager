from sqlalchemy import BigInteger, Column, Enum, ForeignKey, String, Text
from sqlalchemy.orm import relationship

from app.models.Base import BaseModel
from app.models.enums import ProjectStatus


class Project(BaseModel):
    __tablename__ = "projects"

    workspace_id = Column(
        BigInteger, ForeignKey("workspaces.id", ondelete="CASCADE"), nullable=False
    )
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(Enum(ProjectStatus), default=ProjectStatus.ACTIVE, nullable=False)

    workspace = relationship("Workspace", back_populates="projects")
    tickets = relationship(
        "Ticket", back_populates="project", cascade="all, delete-orphan"
    )
