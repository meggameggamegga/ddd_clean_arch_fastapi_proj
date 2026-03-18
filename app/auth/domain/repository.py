from abc import abstractmethod, ABC

from app.auth.domain.entity import AuthToken


class BaseAuthRepository(ABC):

    @abstractmethod
    async def add(self, auth_token: AuthToken): ...

    @abstractmethod
    async def get_by_access_token(self, access_token: str) -> AuthToken: ...

    @abstractmethod
    async def get_by_refresh_token(self, refresh_token: str) -> AuthToken: ...

    @abstractmethod
    async def update(self, auth_token: AuthToken): ...
