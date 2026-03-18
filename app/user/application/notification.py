from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class Notification:
    title: str
    text: str


@dataclass
class BaseNotificationClient(ABC):

    @abstractmethod
    async def send(self, notification: Notification): ...
