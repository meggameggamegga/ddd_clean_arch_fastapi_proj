from dataclasses import dataclass

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select

from app.auth.domain.entity import AuthToken
from app.auth.domain.exceptions import AuthTokenError
from app.auth.domain.repository import BaseAuthRepository
from app.auth.domain.vo import TokenID
from app.auth.infra.models import AuthTokenModel
from app.common.application.exceptions import RepoError
from app.common.infra.db.repository import SQLAlchemyRepository


@dataclass
class SQLAlchemyAuthRepository(BaseAuthRepository, SQLAlchemyRepository):

    async def add(self, user: AuthToken) -> None:
        model = AuthTokenModel.from_entity(user)
        self.session.add(model)
        try:
            await self.session.flush((model,))
        except SQLAlchemyError as e:
            raise RepoError from e

    async def update(self, user: AuthToken) -> None:
        model = AuthTokenModel.from_entity(user)
        try:
            await self.session.merge(model)
        except SQLAlchemyError as e:
            raise RepoError from e

    async def get_by_access_token(self, access_token: str) -> AuthToken | None:
        auth_token = await self.session.scalar(
            select(AuthTokenModel).where(AuthTokenModel.access_token == access_token)
        )
        if not auth_token:
            raise AuthTokenError()
        return auth_token.to_entity()

    async def get_by_refresh_token(self, refresh_token: str) -> AuthToken:
        auth_token = await self.session.scalar(
            select(AuthTokenModel).where(AuthTokenModel.refresh_token == refresh_token)
        )
        if not auth_token:
            raise AuthTokenError()
        return auth_token.to_entity()
