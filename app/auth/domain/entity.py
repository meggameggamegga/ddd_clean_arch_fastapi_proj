from dataclasses import dataclass, field

from app.auth.domain.vo import TokenID, TokenType, AccessToken, RefreshToken
from app.common.domain.entity import Entity
from app.common.domain.vo import TimeObject
from app.user.domain.vo import UserID


@dataclass
class AuthToken(Entity[TokenID]):

    user_id: UserID
    access_token: AccessToken
    refresh_token: RefreshToken
    is_revoked: bool = False

    @classmethod
    def create(cls, user_id: UserID, access_token: AccessToken, refresh_token: RefreshToken):
        return cls(
            id=TokenID(),
            user_id=user_id,
            access_token=access_token,
            refresh_token=refresh_token,
        )

    def revoke(self):
        self.is_revoked = True

    @property
    def is_expired(self) -> bool:
        return self.access_token.is_expired or self.refresh_token.is_expired

    def update_access_token(self, access_token: AccessToken):
        self.updated_at = TimeObject()
        self.access_token = access_token
