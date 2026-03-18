from collections import deque
from dataclasses import dataclass, field
import logging
from typing import Iterable

from dishka import AsyncContainer, Scope

from app.common.application.mediator.command import BaseCommand, BaseCommandHandler, Result
from app.common.application.mediator.event import BaseEvent, BaseEventHandler
from app.common.application.mediator.registry import (
    BaseCommandRegistry,
    BaseEventRegistry,
    BaseQueryRegistry,
)
from app.common.application.mediator.query import BaseQuery

logger = logging.getLogger(__name__)


@dataclass(eq=False)
class Mediator:
    command_registry: BaseCommandRegistry
    event_registry: BaseEventRegistry
    query_registry: BaseQueryRegistry

    _container: AsyncContainer = field(kw_only=True)

    async def _handle_command(
        self, command: BaseCommand, handler_type: type[BaseCommandHandler]
    ) -> Result:
        async with self._container(scope=Scope.REQUEST) as container:
            handler: BaseCommandHandler = await container.get(handler_type)
            result = await handler.handle(command)
            return result

    async def send(self, command: BaseCommand):
        handler_type = self.command_registry.resolve(command)

        events_queue = deque()

        result = await self._handle_command(command, handler_type)
        events_queue.extend(result.events)

        for event in events_queue:
            await self._try_handle_event(event, events_queue)

        return result.result

    async def _handle_event(
        self, event: BaseEvent, handler_type: type[BaseEventHandler]
    ) -> Iterable[BaseEvent]:
        async with self._container(scope=Scope.REQUEST) as container:
            handler = await container.get(handler_type)
            events = await handler.handle(event)
        return events

    async def _try_handle_event(self, event: BaseEvent, event_queue: deque) -> None:
        event_handlers = self.event_registry.resolve(event)

        for event_handler in event_handlers:
            try:
                events = await self._handle_event(event, event_handler)
                event_queue.extend(events)
            except Exception as exc:
                # TODO: Add some logic
                # Its okay bcs in events not should be a main app logic
                logger.warning("Handle event error Event=%s error=%s", event, exc)
                ...

    async def query(self, query: BaseQuery):
        handler_type = self.query_registry.resolve(query)

        async with self._container(scope=Scope.REQUEST) as container:
            handler = await container.get(handler_type)
            return await handler.handle(query)
