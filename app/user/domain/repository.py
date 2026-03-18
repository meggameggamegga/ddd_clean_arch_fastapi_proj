from abc import ABC, abstractmethod

from app.user.domain.entity import User
from app.user.domain.vo import Email, UserID


class BaseUserRepository(ABC):

    @abstractmethod
    async def add(self, user: User) -> None: ...

    @abstractmethod
    async def update(self, user: User) -> None: ...

    @abstractmethod
    async def get_by_id(self, user_id: UserID) -> User | None: ...

    @abstractmethod
    async def get_by_email(self, email: Email) -> User | None: ...

    @abstractmethod
    async def try_get_by_email(self, email: Email) -> User: ...

    @abstractmethod
    async def try_get_by_id(self, user_id: UserID) -> User: ...
