from collections import defaultdict
from dataclasses import dataclass, field
from typing import Iterable, Type

from dishka import AsyncContainer, Scope

from app.common.application.mediator.command import BaseCommand, BaseCommandHandler
from app.common.application.mediator.event import BaseEvent, BaseEventHandler
from app.common.application.mediator.query import BaseQuery, BaseQueryHandler


@dataclass(eq=False)
class BaseCommandRegistry:
    _registry: dict[type[BaseCommand], Type[BaseCommandHandler]] = field(default_factory=dict)

    def register(self, command_type: type[BaseCommand], usecase: Type[BaseCommandHandler]):
        self._registry[command_type] = usecase

    def resolve(self, command: BaseCommand) -> Type[BaseCommandHandler]:
        if type(command) not in self._registry:
            raise RuntimeError(f"Command {type(command)} not registered")
        return self._registry[type(command)]

    def merge(self, registry: "BaseCommandRegistry") -> "BaseCommandRegistry":
        for command, usecase in registry._registry.items():
            self.register(command, usecase)
        return self


@dataclass(eq=False)
class BaseEventRegistry:
    _registry: defaultdict[type[BaseEvent], list[Type[BaseEventHandler]]] = field(
        default_factory=lambda: defaultdict(list)
    )

    def register(self, event_type: type[BaseEvent], handlers: Iterable[Type[BaseEventHandler]]):
        self._registry[event_type].extend(handlers)

    def resolve(self, event_type: BaseEvent) -> Iterable[Type[BaseEventHandler]]:
        if type(event_type) not in self._registry:
            raise RuntimeError(f"Event {type(event_type)} not registered")
        return self._registry[type(event_type)]

    def merge(self, registry: "BaseEventRegistry") -> "BaseEventRegistry":
        for event, handler in registry._registry.items():
            self.register(event, handler)
        return self


@dataclass(eq=False)
class BaseQueryRegistry:
    _registry: dict[type[BaseQuery], Type[BaseQueryHandler]] = field(default_factory=dict)

    def register(self, query_type: type[BaseQuery], handler: Type[BaseQueryHandler]):
        self._registry[query_type] = handler

    def resolve(self, query: BaseQuery) -> Type[BaseQueryHandler]:
        if type(query) not in self._registry:
            raise RuntimeError(f"Queryl {type(query)} not registered")
        return self._registry[type(query)]

    def merge(self, registry: "BaseQueryRegistry") -> "BaseQueryRegistry":
        for query, handler in registry._registry.items():
            self.register(query, handler)
        return self
