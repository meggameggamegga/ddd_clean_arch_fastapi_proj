from dishka import AnyOf, Provider, Scope, provide

from app.auth.application.commands.login import LoginCommandHandler
from app.auth.application.commands.logout import LogoutCommandHandler
from app.auth.application.commands.refresh import RefreshCommandHandler
from app.auth.domain.repository import BaseAuthRepository
from app.auth.infra.repository import SQLAlchemyAuthRepository
from app.auth.infra.services import JWTService
from app.common.infra.config import Config


class AuthProvider(Provider):
    scope = Scope.REQUEST

    # REPOSITORIES
    auth_repo = provide(
        SQLAlchemyAuthRepository, provides=AnyOf[BaseAuthRepository, SQLAlchemyAuthRepository]
    )

    # SERVICES
    @provide
    async def jwt_service(self, config: Config) -> JWTService:
        return JWTService(
            secret_key=config.jwt.secret_key,
            access_expire=config.jwt.access_expire_hours,
            refresh_expire=config.jwt.refresh_expire_days,
            algorithm=config.jwt.algorithm,
        )

    # USECASES
    login_command = provide(LoginCommandHandler)
    logout_command = provide(LogoutCommandHandler)
    refresh_command = provide(RefreshCommandHandler)
