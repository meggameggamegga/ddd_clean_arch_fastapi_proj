from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Iterable, TypeVar, Generic

from app.common.domain.events import BaseEvent


CT = TypeVar("CT", bound="BaseCommand")

R = TypeVar("R")
E = TypeVar("E")


@dataclass
class Result(Generic[R]):
    result: R
    events: Iterable[BaseEvent]


@dataclass
class BaseCommand(ABC): ...


@dataclass
class BaseCommandHandler(ABC, Generic[CT, R]):

    @abstractmethod
    async def handle(self, command: CT) -> Result[R]: ...
