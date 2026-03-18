from dataclasses import dataclass

from httpx import AsyncClient

from app.common.infra.integrations.exceptions import NotifyError
from app.user.application.notification import BaseNotificationClient, Notification


@dataclass
class TelegramNotificationClient(BaseNotificationClient):
    bot_token: str
    chat_id: int
    http_client: AsyncClient
    url: str

    def _format_notification(self, notification: Notification) -> str:
        return f"{notification.title}\n{notification.text}\n"

    async def send(self, notification: Notification) -> None:
        try:
            await self.http_client.get(
                url=f"{self.url}/bot{self.bot_token}/sendMessage",
                params={
                    "chat_id": self.chat_id,
                    "text": self._format_notification(notification=notification),
                },
            )
        except Exception as exc:
            print(exc,'TELEGRAM')
            raise NotifyError from exc
