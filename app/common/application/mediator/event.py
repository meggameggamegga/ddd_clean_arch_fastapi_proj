from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Iterable, TypeVar, Any, Generic

from app.common.domain.events import BaseEvent

ET = TypeVar("ET", bound=BaseEvent)


EventStore = Iterable[ET]


@dataclass
class BaseEventHandler(ABC, Generic[ET]):

    @abstractmethod
    async def handle(self, event: ET) -> EventStore: ...
