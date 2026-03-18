from datetime import datetime
from unittest.mock import AsyncMock, Mock

import pytest

from app.auth.application.commands.login import LoginCommand, LoginCommandHandler
from app.auth.application.commands.logout import LogoutCommand, LogoutCommandHandler
from app.auth.application.commands.refresh import RefreshCommand, RefreshCommandHandler
from app.auth.domain.entity import AuthToken
from app.auth.domain.vo import AccessToken, RefreshToken, TokenID
from app.common.domain.vo import TimeObject
from app.user.domain.entity import User
from app.user.domain.vo import Email, UserID


class TestAuthApplication:

    @pytest.fixture
    def simple_user(self):
        user = User(
            id=UserID(),
            email=Email("example@domain.com"),
            username="username",
            creator_id=UserID(),
        )
        return user

    @pytest.fixture
    def auth_token(self):
        auth_token = AuthToken(
            id=TokenID(),
            user_id=UserID(),
            access_token=AccessToken(value="123", expire_at=TimeObject()),
            refresh_token=RefreshToken(value="123", expire_at=TimeObject()),
            is_revoked=False,
        )
        return auth_token

    @pytest.fixture
    def user_repo(self) -> AsyncMock:
        return AsyncMock()

    @pytest.fixture
    def auth_repo(self) -> AsyncMock:
        return AsyncMock()

    @pytest.fixture
    def jwt_service(self) -> Mock:
        return Mock()

    @pytest.fixture
    def uow(self) -> AsyncMock:
        return AsyncMock()

    @pytest.fixture
    def login_command_handler(self, user_repo, jwt_service, auth_repo, uow) -> LoginCommandHandler:
        return LoginCommandHandler(
            user_repo=user_repo,
            jwt_service=jwt_service,
            auth_repo=auth_repo,
            uow=uow,
        )

    @pytest.fixture
    def logout_command_handler(self, auth_repo, uow) -> LogoutCommandHandler:
        return LogoutCommandHandler(
            auth_repo=auth_repo,
            uow=uow,
        )

    @pytest.fixture
    def refresh_command_handler(
        self, user_repo, jwt_service, auth_repo, uow
    ) -> RefreshCommandHandler:
        return RefreshCommandHandler(
            user_repo=user_repo,
            jwt_service=jwt_service,
            auth_repo=auth_repo,
            uow=uow,
        )

    @pytest.mark.asyncio
    async def test_refresh_command_handler(
        self,
        simple_user,
        auth_token,
        auth_repo,
        user_repo,
        jwt_service,
        uow,
        refresh_command_handler: RefreshCommandHandler,
    ):
        payload = {"sub": str(simple_user.id.as_generic())}

        jwt_service.decode_refresh_token.return_value = payload
        auth_repo.get_by_refresh_token.return_value = auth_token
        user_repo.try_get_by_id.return_value = simple_user
        jwt_service.create_access_token.return_value = ("access_token", datetime.now())

        result = await refresh_command_handler.handle(RefreshCommand("refresh_token"))

        assert isinstance(result.result, AuthToken)
        auth_repo.update.assert_called_once()
        uow.commit.assert_called_once()

    @pytest.mark.asyncio
    async def test_login_command_handler(
        self,
        simple_user,
        user_repo,
        auth_repo,
        jwt_service,
        uow,
        login_command_handler: LoginCommandHandler,
    ):
        email = "example@domain.com"

        user_repo.try_get_by_email.return_value = simple_user

        jwt_service.create_access_token.return_value = ("access_token_value", datetime.now())
        jwt_service.create_refresh_token.return_value = ("refresh_token_value", datetime.now())

        result = await login_command_handler.handle(LoginCommand(email))

        assert isinstance(result.result, AuthToken)
        auth_repo.add.assert_called_once()
        uow.commit.assert_called_once()

    @pytest.mark.asyncio
    async def test_logout_command_handler(
        self,
        auth_token,
        auth_repo,
        uow,
        logout_command_handler: LogoutCommandHandler,
    ):
        access_token = "access_token"
        auth_repo.get_by_access_token.return_value = auth_token

        result = await logout_command_handler.handle(LogoutCommand(access_token))

        assert auth_token.is_revoked == True
        assert result.result is True
        auth_repo.update.assert_called_once()
        uow.commit.assert_called_once()
