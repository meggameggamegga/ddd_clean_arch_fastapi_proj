from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.common.application.exceptions import RepoError
from app.common.infra.db.repository import SQLAlchemyRepository
from app.user.domain.entity import User
from app.user.domain.exceptions import UserNotFoundError
from app.user.domain.repository import BaseUserRepository
from app.user.domain.vo import Email, UserID
from app.user.infra.db.models import UserModel


@dataclass
class SQLAlchemyUserRepository(BaseUserRepository, SQLAlchemyRepository):

    async def add(self, user: User) -> None:
        model = UserModel.from_entity(user)
        self.session.add(model)
        try:
            await self.session.flush((model,))
        except SQLAlchemyError as e:
            raise RepoError from e

    async def update(self, user: User) -> None:
        model = UserModel.from_entity(user)
        try:
            await self.session.merge(model)
        except SQLAlchemyError as e:
            raise RepoError from e

    async def try_get_by_email(self, email: Email) -> User:
        user = await self.session.scalar(select(UserModel).where(UserModel.email == str(email)))
        if not user:
            raise UserNotFoundError("User not found")
        return user.to_entity()

    async def get_by_email(self, email: Email) -> User | None:
        user = await self.session.scalar(select(UserModel).where(UserModel.email == str(email)))
        return user.to_entity() if user else None

    async def get_by_id(self, user_id: UserID) -> User | None:
        user = await self.session.get(UserModel, user_id.as_generic())
        return user.to_entity() if user else None

    async def try_get_by_id(self, user_id: UserID) -> User:
        user = await self.session.get(UserModel, user_id.as_generic())
        if not user:
            raise UserNotFoundError(user_id)
        return user.to_entity()
