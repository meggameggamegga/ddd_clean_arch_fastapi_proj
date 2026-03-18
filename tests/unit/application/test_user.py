from unittest.mock import AsyncMock
from uuid import uuid4

import pytest


from app.auth.application.dto import CurrentUser
from app.common.application.mediator.command import Result
from app.user.application.commands.add_user_role import (
    AddUserRoleCommand,
    AddUserRoleCommandHandler,
)
from app.user.application.commands.create_user import CreateUserCommand, CreateUserCommandHandler
from app.user.domain.entity import User
from app.user.domain.exceptions import UserAlreadyExistError, UserPermissionError
from app.user.domain.vo import Email, UserID, UserRole


class TestUserApplication:

    @pytest.fixture
    def simple_user(self):
        return User(
            id=UserID(),
            email=Email("example@domain.com"),
            username="username",
            creator_id=UserID(),
        )

    @pytest.fixture
    def admin_user(self) -> User:
        return User(
            id=UserID(),
            email=Email("example@domain.com"),
            username="username",
            creator_id=UserID(),
            roles=[UserRole.ADMIN],
        )

    @pytest.fixture
    def user_repo(self) -> AsyncMock:
        return AsyncMock()

    @pytest.fixture
    def uow(self) -> AsyncMock:
        return AsyncMock()

    @pytest.fixture
    def create_handler(self, user_repo, uow) -> CreateUserCommandHandler:
        return CreateUserCommandHandler(user_repo, uow)

    @pytest.fixture
    def add_role_handler(self, user_repo, uow) -> AddUserRoleCommandHandler:
        return AddUserRoleCommandHandler(user_repo, uow)

    @pytest.mark.asyncio
    async def test_create_user_success(
        self,
        user_repo,
        uow,
        create_handler: CreateUserCommandHandler,
    ):
        command = CreateUserCommand(
            email="example@domain.com",
            username="user_name",
            current_user=CurrentUser(user_id=UserID(), roles=[UserRole.ADMIN]),
        )
        user_repo.get_by_email.return_value = None

        result = await create_handler.handle(command)

        assert isinstance(result.result, User)
        assert isinstance(result, Result)
        assert result.result.email.value == "example@domain.com"
        assert result.result.username == "user_name"

        user_repo.get_by_email.assert_called_once()
        user_repo.add.assert_called_once()
        uow.commit.assert_called_once()

    @pytest.mark.asyncio
    async def test_create_user_permission_error(self, create_handler: CreateUserCommandHandler):
        command = CreateUserCommand(
            email="example@domain.com",
            username="user_name",
            current_user=CurrentUser(user_id=UserID(), roles=[UserRole.USER]),
        )
        with pytest.raises(UserPermissionError):
            await create_handler.handle(command)

    @pytest.mark.asyncio
    async def test_create_user_exist_error(
        self,
        simple_user,
        user_repo,
        create_handler: CreateUserCommandHandler,
    ):
        command = CreateUserCommand(
            email="example@domain.com",
            username="username",
            current_user=CurrentUser(user_id=UserID(), roles=[UserRole.ADMIN]),
        )
        user_repo.get_by_email.return_value = simple_user

        with pytest.raises(UserAlreadyExistError):
            await create_handler.handle(command)

    @pytest.mark.asyncio
    async def test_add_user_role_success(
        self,
        simple_user,
        user_repo,
        uow,
        add_role_handler: AddUserRoleCommandHandler,
    ):
        command = AddUserRoleCommand(
            user_id=simple_user.id.as_generic(),
            role="ADMIN",
            current_user=CurrentUser(user_id=UserID(), roles=[UserRole.ADMIN]),
        )
        user_repo.try_get_by_id.return_value = simple_user

        result = await add_role_handler.handle(command)

        assert isinstance(result, Result)
        assert isinstance(result.result, User)
        assert "ADMIN" in result.result.roles

        user_repo.update.assert_called_once()
        uow.commit.assert_called_once()

    @pytest.mark.asyncio
    async def test_add_user_role_permission_error(
        self,
        simple_user,
        user_repo,
        uow,
        add_role_handler: AddUserRoleCommandHandler,
    ):
        command = AddUserRoleCommand(
            user_id=simple_user.id.as_generic(),
            role="ADMIN",
            current_user=CurrentUser(user_id=UserID(), roles=[UserRole.USER]),
        )
        user_repo.try_get_by_id.return_value = simple_user

        with pytest.raises(UserPermissionError):
            await add_role_handler.handle(command)

        user_repo.update.assert_not_called()
        uow.commit.assert_not_called()
