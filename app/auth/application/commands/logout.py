from dataclasses import dataclass

from app.auth.domain.repository import BaseAuthRepository
from app.common.application.mediator.command import BaseCommand, BaseCommandHandler, Result
from app.common.application.uow import BaseUnitOfWork


@dataclass
class LogoutCommand(BaseCommand):
    access_token: str


@dataclass
class LogoutCommandHandler(BaseCommandHandler[LogoutCommand, bool]):
    auth_repo: BaseAuthRepository
    uow: BaseUnitOfWork

    async def handle(self, command: LogoutCommand) -> Result[bool]:
        auth_token = await self.auth_repo.get_by_access_token(command.access_token)

        if auth_token:
            auth_token.revoke()
            await self.auth_repo.update(auth_token)
            await self.uow.commit()

        return Result(result=True, events=auth_token.pull_events())
