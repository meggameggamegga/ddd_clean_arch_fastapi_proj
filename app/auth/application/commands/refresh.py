from dataclasses import dataclass

from app.auth.domain.entity import AuthToken
from app.auth.domain.exceptions import AuthTokenError
from app.auth.domain.repository import BaseAuthRepository
from app.auth.domain.vo import AccessToken
from app.auth.infra.services import JWTService
from app.common.application.mediator.command import BaseCommand, BaseCommandHandler, Result
from app.common.application.uow import BaseUnitOfWork
from app.common.domain.vo import TimeObject
from app.user.domain.repository import BaseUserRepository
from app.user.domain.vo import UserID


@dataclass
class RefreshCommand(BaseCommand):
    refresh_token: str


@dataclass
class RefreshCommandHandler(BaseCommandHandler[RefreshCommand, AuthToken]):
    user_repo: BaseUserRepository
    auth_repo: BaseAuthRepository
    jwt_service: JWTService
    uow: BaseUnitOfWork

    async def handle(self, command: RefreshCommand) -> Result[AuthToken]:
        payload = self.jwt_service.decode_refresh_token(command.refresh_token)

        user_id = payload.get("sub")
        if not user_id:
            raise AuthTokenError()

        auth_token = await self.auth_repo.get_by_refresh_token(command.refresh_token)
        if auth_token.is_expired or auth_token.is_revoked:
            raise AuthTokenError()

        user = await self.user_repo.try_get_by_id(UserID(user_id))

        access_data = {"sub": str(user.id), "roles": user.roles}
        access_token_value, expire = self.jwt_service.create_access_token(access_data)

        auth_token.update_access_token(AccessToken(access_token_value, TimeObject(expire)))
        await self.auth_repo.update(auth_token)
        await self.uow.commit()

        return Result(result=auth_token, events=auth_token.pull_events())
