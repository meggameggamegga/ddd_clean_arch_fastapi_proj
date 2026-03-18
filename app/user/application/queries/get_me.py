from dataclasses import dataclass

from app.auth.application.dto import CurrentUser
from app.common.application.mediator.query import BaseQuery, BaseQueryHandler
from app.user.domain.entity import User
from app.user.domain.repository import BaseUserRepository


@dataclass(frozen=True)
class GetMeQuery(BaseQuery):
    current_user: CurrentUser


@dataclass
class GetMeQueryHandler(BaseQueryHandler[GetMeQuery, User]):
    user_repo: BaseUserRepository

    async def handle(self, query: GetMeQuery) -> User:
        return await self.user_repo.try_get_by_id(query.current_user.user_id)
