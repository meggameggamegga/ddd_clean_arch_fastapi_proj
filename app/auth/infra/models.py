from datetime import datetime
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.auth.domain.entity import AuthToken
from app.auth.domain.vo import AccessToken, RefreshToken, TokenID
from app.common.domain.vo import TimeObject
from app.common.infra.db.models import Base, TimestampMixin
from app.user.domain.vo import UserID


class AuthTokenModel(Base, TimestampMixin):
    __tablename__ = "auth_tokens"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    access_token: Mapped[str] = mapped_column(nullable=False)
    refresh_token: Mapped[str] = mapped_column(nullable=False)
    access_token_expire: Mapped[datetime] = mapped_column(nullable=False)
    refresh_token_expire: Mapped[datetime] = mapped_column(nullable=False)
    is_revoked: Mapped[bool] = mapped_column(default=False)

    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))

    @classmethod
    def from_entity(cls, auth_token: AuthToken) -> "AuthTokenModel":
        return cls(
            id=auth_token.id.value,
            access_token=auth_token.access_token.value,
            refresh_token=auth_token.refresh_token.value,
            access_token_expire=auth_token.access_token.expire_at.as_generic(),
            refresh_token_expire=auth_token.refresh_token.expire_at.as_generic(),
            user_id=auth_token.user_id.value,
            is_revoked=auth_token.is_revoked,
            created_at=auth_token.created_at.as_generic(),
            updated_at=auth_token.updated_at.as_generic(),
        )

    def to_entity(self) -> AuthToken:
        return AuthToken(
            id=TokenID(self.id),
            access_token=AccessToken(self.access_token, TimeObject(self.access_token_expire)),
            refresh_token=RefreshToken(self.refresh_token, TimeObject(self.refresh_token_expire)),
            user_id=UserID(self.user_id),
            is_revoked=self.is_revoked,
            created_at=TimeObject(self.created_at),
            updated_at=TimeObject(self.updated_at),
        )
