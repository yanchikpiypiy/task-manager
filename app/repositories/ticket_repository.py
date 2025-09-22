from sqlalchemy.ext.asyncio import AsyncSession

from app.models.Ticket import Ticket
from app.repositories.base_repository import BaseRepository


class TicketRepository(BaseRepository):
    def __init__(self, session: AsyncSession, model: Ticket = Ticket) -> None:
        super().__init__(session, model)
