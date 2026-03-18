from dataclasses import dataclass

from app.common.application.mediator.event import BaseEventHandler, EventStore
from app.user.application.notification import BaseNotificationClient, Notification
from app.user.domain.events import UserCreatedEvent


@dataclass
class UserCreatedEventHandler(BaseEventHandler[UserCreatedEvent]):
    notification: BaseNotificationClient

    async def handle(self, event: UserCreatedEvent) -> EventStore:
        await self.notification.send(
            Notification(
                title="New created user",
                text=f"New user {event.user_id.as_generic()}",
            )
        )
        return []
