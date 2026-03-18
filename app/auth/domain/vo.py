from dataclasses import dataclass
from datetime import datetime, timezone
import enum

from app.common.domain.vo import BaseID, TimeObject, ValueObject


class TokenID(BaseID):
    pass


class TokenType(str, enum.Enum):
    ACCESS = "access"
    REFRESH = "refresh"


@dataclass(frozen=True)
class AccessToken(ValueObject[str]):
    expire_at: TimeObject

    def validate(self): ...

    @property
    def is_expired(self) -> bool:
        return TimeObject() > self.expire_at


@dataclass(frozen=True)
class RefreshToken(ValueObject[str]):
    expire_at: TimeObject

    def validate(self): ...

    @property
    def is_expired(self) -> bool:
        return TimeObject() > self.expire_at
