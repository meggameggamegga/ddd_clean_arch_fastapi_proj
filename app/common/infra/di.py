from functools import lru_cache
from typing import AsyncIterable

from dishka import (
    AnyOf,
    AsyncContainer,
    Provider,
    Scope,
    from_context,
    make_async_container,
    provide,
)
from httpx import AsyncClient

from app.auth.infra.di import AuthProvider
from app.common.application.mediator.mediator import Mediator
from app.common.application.mediator.registry import (
    BaseCommandRegistry,
    BaseEventRegistry,
    BaseQueryRegistry,
)
from app.common.infra.config import Config, get_config
from app.common.infra.db.connection import create_engine, create_pool
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

from app.common.application.uow import BaseUnitOfWork
from app.common.infra.db.uow import SQLAlchemyUOW

from app.common.application.mediator.registry import BaseCommandRegistry
from app.auth.application.registry import registry_commands as auth_commands

from app.common.infra.integrations.notification.telegram import TelegramNotificationClient
from app.user.application.notification import BaseNotificationClient
from app.user.application.registry import registry_commands as user_commands
from app.user.application.registry import registry_queires as user_queries
from app.user.application.registry import registry_events as user_events
from app.user.infra.di import UserProvider


class CommonProvider(Provider):

    # COMMONS
    config = from_context(provides=Config, scope=Scope.APP)

    @provide(scope=Scope.APP)
    async def get_engine(self, config: Config) -> AsyncIterable[AsyncEngine]:
        engine = create_engine(config.db)
        yield engine
        await engine.dispose()

    @provide(scope=Scope.APP)
    def get_pool(self, engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
        return create_pool(engine)

    @provide(scope=Scope.REQUEST)
    async def get_session(
        self, pool: async_sessionmaker[AsyncSession]
    ) -> AsyncIterable[AsyncSession]:
        async with pool() as session:
            yield session

    @provide(scope=Scope.REQUEST)
    async def unit_of_work(self, session: AsyncSession) -> AnyOf[BaseUnitOfWork, SQLAlchemyUOW]:
        return SQLAlchemyUOW(session=session)

    @provide(scope=Scope.APP)
    async def command_registry(self) -> BaseCommandRegistry:
        registry = BaseCommandRegistry().merge(auth_commands()).merge(user_commands())
        return registry

    @provide(scope=Scope.APP)
    async def event_registry(self) -> BaseEventRegistry:
        registry = BaseEventRegistry().merge(user_events())
        return registry

    @provide(scope=Scope.APP)
    async def query_registry(self) -> BaseQueryRegistry:
        registry = BaseQueryRegistry().merge(user_queries())
        return registry

    @provide(scope=Scope.APP)
    async def mediator(
        self,
        container: AsyncContainer,
        commands: BaseCommandRegistry,
        queries: BaseQueryRegistry,
        events: BaseEventRegistry,
    ) -> Mediator:
        mediator = Mediator(
            command_registry=commands,
            query_registry=queries,
            event_registry=events,
            _container=container,
        )
        return mediator

    @provide(scope=Scope.REQUEST)
    async def notification_client(
        self, config: Config
    ) -> AnyOf[BaseNotificationClient, TelegramNotificationClient]:
        return TelegramNotificationClient(
            bot_token=config.tg.token,
            chat_id=config.tg.chat_id,
            url=config.tg.url,
            http_client=AsyncClient(),
        )


@lru_cache(1)
def get_container() -> AsyncContainer:
    return _init_container()


def _init_container() -> AsyncContainer:
    container = make_async_container(
        CommonProvider(),
        UserProvider(),
        AuthProvider(),
        context={Config: get_config()},
    )
    return container
