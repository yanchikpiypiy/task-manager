from sqlalchemy import BigInteger, Column, Enum, ForeignKey, String, Text
from sqlalchemy.orm import relationship

from app.models.Base import BaseModel
from app.models.enums import TicketPriority, TicketStatus, TicketType


class Ticket(BaseModel):
    __tablename__ = "tickets"

    project_id = Column(
        BigInteger, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(Enum(TicketStatus), default=TicketStatus.OPEN, nullable=False)
    priority = Column(
        Enum(TicketPriority), default=TicketPriority.MEDIUM, nullable=False
    )
    ticket_type = Column(Enum(TicketType), default=TicketType.TASK, nullable=False)

    assigned_to = Column(BigInteger, ForeignKey("users.id"), nullable=True)
    created_by = Column(BigInteger, ForeignKey("users.id"), nullable=False)

    project = relationship("Project", back_populates="tickets")
    assignee = relationship("User", foreign_keys=[assigned_to])
    creator = relationship("User", foreign_keys=[created_by])
