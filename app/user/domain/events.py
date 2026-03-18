from dataclasses import dataclass

from app.common.domain.events import BaseEvent
from app.user.domain.vo import UserID


@dataclass(frozen=True)
class UserCreatedEvent(BaseEvent):
    event_title = "CREATED_USER"
    user_id: UserID
    creator_id: UserID
