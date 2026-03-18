from datetime import timedelta
from functools import lru_cache
from uuid import UUID

from pydantic import BaseModel, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class DbConfig(BaseModel):
    username: str
    password: str
    host: str
    port: int
    name: str
    echo: bool = True

    @property
    def url(self) -> str:
        return f"postgresql+asyncpg://{self.username}:{self.password}@{self.host}:{self.port}/{self.name}"


class AdminConfig(BaseModel):
    admin_id: str
    email: str
    username: str


class JwtConfig(BaseModel):
    access_expire_hours: timedelta
    refresh_expire_days: timedelta
    secret_key: str
    algorithm: str

    @field_validator("access_expire_hours", mode="before")
    @classmethod
    def convert_access_expire_to_timedelta(cls, v) -> timedelta:
        return timedelta(hours=int(v))

    @field_validator("refresh_expire_days", mode="before")
    @classmethod
    def convert_refresh_expire_to_timedelta(cls, v) -> timedelta:
        return timedelta(days=int(v))


class TgConfig(BaseModel):
    token: str
    chat_id: int
    url: str = "https://api.telegram.org"


class Config(BaseSettings):

    db: DbConfig
    tg: TgConfig
    admin: AdminConfig
    jwt: JwtConfig
    model_config = SettingsConfigDict(
        env_file=".env",
        env_nested_delimiter="__",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache(1)
def get_config() -> Config:
    return Config()  # type: ignore
