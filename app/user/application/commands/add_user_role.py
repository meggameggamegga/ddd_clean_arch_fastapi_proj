from dataclasses import dataclass
from uuid import UUID

from app.auth.application.dto import CurrentUser
from app.common.application.mediator.command import BaseCommand, BaseCommandHandler, Result
from app.common.application.uow import BaseUnitOfWork
from app.user.domain.entity import User
from app.user.domain.exceptions import UserPermissionError, UserAlreadyExistError
from app.user.domain.repository import BaseUserRepository
from app.user.domain.vo import Email, UserID, UserRole


@dataclass
class AddUserRoleCommand(BaseCommand):
    user_id: UUID
    role: str
    current_user: CurrentUser


@dataclass
class AddUserRoleCommandHandler(BaseCommandHandler[AddUserRoleCommand, User]):
    user_repo: BaseUserRepository
    uow: BaseUnitOfWork

    async def handle(self, command: AddUserRoleCommand) -> Result[User]:
        self._validate_premission(command.current_user)

        role = UserRole(command.role)
        user = await self.user_repo.try_get_by_id(UserID(command.user_id))

        user.add_role(role)
        await self.user_repo.update(user)
        await self.uow.commit()

        return Result(result=user, events=user.pull_events())

    def _validate_premission(self, current_user: CurrentUser) -> None:
        if UserRole.ADMIN not in current_user.roles:
            raise UserPermissionError()
