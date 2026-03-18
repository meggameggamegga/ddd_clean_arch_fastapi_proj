from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.auth.domain.entity import AuthToken


class LoginRequestSchema(BaseModel):
    email: str


class LoginResponseSchema(BaseModel):
    user_id: UUID
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    expire: datetime

    @classmethod
    def from_entity(cls, auth_token: AuthToken):
        return cls(
            user_id=auth_token.user_id.value,
            access_token=auth_token.access_token.value,
            refresh_token=auth_token.refresh_token.value,
            expire=auth_token.access_token.expire_at.as_generic(),
        )

class RefreshRequestSchema(BaseModel):
    refresh_token: str
