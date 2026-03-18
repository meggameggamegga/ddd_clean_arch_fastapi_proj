from dataclasses import dataclass
from datetime import datetime, timedelta
import enum
from typing import Any

import jwt


from app.auth.infra.exceptions import InvalidAccessTokenError, InvalidRefreshTokenError


# Infrastructure token type enum
class TokenType(str, enum.Enum):
    ACCESS = "access"
    REFRESH = "refresh"


@dataclass
class JWTService:
    secret_key: str
    access_expire: timedelta
    refresh_expire: timedelta
    algorithm: str = "HS256"

    def create_access_token(self, data: dict[str, Any]) -> tuple[str, datetime]:
        to_encode = data.copy()
        expire = datetime.now() + self.access_expire
        to_encode.update({"exp": expire, "type": TokenType.ACCESS})
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm), expire

    def create_refresh_token(self, data: dict[str, Any]) -> tuple[str, datetime]:
        to_encode = data.copy()
        expire = datetime.now() + self.access_expire
        to_encode.update({"exp": expire, "type": TokenType.REFRESH})
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm), expire

    def decode_access_token(self, access_token: str) -> dict[str, Any]:
        try:
            payload = jwt.decode(access_token, self.secret_key, [self.algorithm])
            if payload["type"] != TokenType.ACCESS:
                raise InvalidAccessTokenError()
            return payload
        except (jwt.ExpiredSignatureError, jwt.DecodeError):
            raise InvalidAccessTokenError()

    def decode_refresh_token(self, access_token: str) -> dict[str, Any]:
        try:
            payload = jwt.decode(access_token, self.secret_key, [self.algorithm])
            if payload["type"] != TokenType.REFRESH:
                raise InvalidRefreshTokenError()
            return payload
        except (jwt.ExpiredSignatureError, jwt.DecodeError):
            raise InvalidRefreshTokenError()
