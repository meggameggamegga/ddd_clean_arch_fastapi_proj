from abc import ABC
from dataclasses import dataclass, field
from datetime import datetime
from typing import ClassVar
from uuid import uuid4, UUID


@dataclass(eq=False, frozen=True)
class BaseEvent(ABC):
    event_title: ClassVar[str]
    event_id: UUID = field(default_factory=uuid4, kw_only=True)
    timestamp: datetime = field(default_factory=datetime.now, kw_only=True)
