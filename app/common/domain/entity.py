from abc import ABC
from dataclasses import dataclass, field
from typing import Generic, TypeVar

from app.common.domain.events import BaseEvent
from app.common.domain.vo import TimeObject


T = TypeVar("T")


@dataclass
class Entity(ABC, Generic[T]):
    id: T = field(kw_only=True)

    created_at: TimeObject = field(default_factory=TimeObject, kw_only=True)
    updated_at: TimeObject = field(default_factory=TimeObject, kw_only=True)
    _events: list[BaseEvent] = field(default_factory=list, kw_only=True)

    def __eq__(self, entity: "Entity") -> bool:
        return self.id == entity.id

    def __hash__(self) -> int:
        return hash(self.id)

    def _registry_event(self, event: BaseEvent):
        self._events.append(event)

    def pull_events(self) -> list[BaseEvent]:
        events = self._events.copy()
        self._events.clear()
        return events
