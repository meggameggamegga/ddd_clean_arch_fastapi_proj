from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Generic, TypeVar
from uuid import UUID, uuid4

T = TypeVar("T")


@dataclass(frozen=True)
class ValueObject(ABC, Generic[T]):
    value: T

    def __post_init__(self) -> None:
        self.validate()

    @abstractmethod
    def validate(self): ...


@dataclass(frozen=True)
class TimeObject(ValueObject[datetime]):
    value: datetime = field(default_factory=lambda: TimeObject.new_datetime())

    def __str__(self):
        return str(self.value)

    def __add__(self, value) -> "TimeObject":
        if isinstance(value, timedelta):
            return TimeObject(self.value + value)
        raise NotImplementedError

    def __lt__(self, other: "TimeObject") -> bool:
        return self.value < other.value

    @classmethod
    def new_datetime(cls) -> "datetime":
        return datetime.now(tz=timezone.utc).replace(tzinfo=None, microsecond=0)

    def as_generic(self) -> datetime:
        return self.value

    def validate(self):
        object.__setattr__(self, "value", self.value.replace(tzinfo=None, microsecond=0))


@dataclass(frozen=True)
class BaseID(ValueObject[UUID]):
    value: UUID = field(default_factory=uuid4)

    def validate(self):
        try:
            UUID(str(self.value))
        except Exception:
            raise ValueError("ID is not valid format")

    def __str__(self) -> str:
        return str(self.value)

    def as_generic(self):
        return self.value
