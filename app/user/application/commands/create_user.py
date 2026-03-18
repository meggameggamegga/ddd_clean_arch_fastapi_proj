from dataclasses import dataclass

from app.auth.application.dto import CurrentUser
from app.common.application.mediator.command import BaseCommand, BaseCommandHandler, Result
from app.common.application.uow import BaseUnitOfWork
from app.user.domain.entity import User
from app.user.domain.exceptions import UserPermissionError, UserAlreadyExistError
from app.user.domain.repository import BaseUserRepository
from app.user.domain.vo import Email, UserRole


@dataclass
class CreateUserCommand(BaseCommand):
    email: str
    username: str
    current_user: CurrentUser


@dataclass
class CreateUserCommandHandler(BaseCommandHandler[CreateUserCommand, User]):
    user_repo: BaseUserRepository
    uow: BaseUnitOfWork

    async def handle(self, command: CreateUserCommand) -> Result[User]:
        current_user = command.current_user
        self._validate_premission(current_user)

        email = Email(command.email)
        is_exist = await self.user_repo.get_by_email(email)
        if is_exist:
            raise UserAlreadyExistError()

        user = User.create(command.username, email, current_user.user_id)
        await self.user_repo.add(user)
        await self.uow.commit()

        return Result(result=user, events=user.pull_events())

    def _validate_premission(self, current_user: CurrentUser) -> None:
        if UserRole.ADMIN not in current_user.roles:
            raise UserPermissionError()
