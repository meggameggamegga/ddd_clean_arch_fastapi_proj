from dataclasses import dataclass

from sqlalchemy.exc import SQLAlchemyError

from app.common.application.exceptions import CommitError, RollbackError
from app.common.application.uow import BaseUnitOfWork

from sqlalchemy.ext.asyncio import AsyncSession


@dataclass
class SQLAlchemyUOW(BaseUnitOfWork):
    session: AsyncSession

    async def commit(self) -> None:
        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            raise CommitError from e

    async def rollback(self):
        try:
            await self.session.rollback()
        except SQLAlchemyError as e:
            raise RollbackError from e
