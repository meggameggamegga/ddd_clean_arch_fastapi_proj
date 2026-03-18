from dataclasses import dataclass


from app.auth.domain.entity import AuthToken
from app.auth.domain.repository import BaseAuthRepository
from app.auth.domain.vo import AccessToken, RefreshToken
from app.auth.infra.services import JWTService
from app.common.application.mediator.command import BaseCommand, BaseCommandHandler, Result
from app.common.application.uow import BaseUnitOfWork
from app.common.domain.vo import TimeObject
from app.user.domain.repository import BaseUserRepository
from app.user.domain.vo import Email


@dataclass
class LoginCommand(BaseCommand):
    email: str


@dataclass
class LoginCommandHandler(BaseCommandHandler[LoginCommand, AuthToken]):
    user_repo: BaseUserRepository
    auth_repo: BaseAuthRepository
    jwt_service: JWTService
    uow: BaseUnitOfWork

    async def handle(self, command: LoginCommand) -> Result[AuthToken]:
        email = Email(command.email)

        user = await self.user_repo.try_get_by_email(email)

        access_token_value, access_expire = self.jwt_service.create_access_token(
            {"sub": str(user.id), "roles": user.roles}
        )
   
        refresh_value, refresh_expire = self.jwt_service.create_refresh_token(
            {"sub": str(user.id)}
        )
        auth_token = AuthToken.create(
            user_id=user.id,
            access_token=AccessToken(access_token_value, TimeObject(access_expire)),
            refresh_token=RefreshToken(refresh_value, TimeObject(refresh_expire)),
        )
        await self.auth_repo.add(auth_token)
        await self.uow.commit()

        return Result(result=auth_token, events=auth_token.pull_events())
