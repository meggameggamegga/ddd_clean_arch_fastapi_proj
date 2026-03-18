from abc import ABC, abstractmethod


class BaseUnitOfWork(ABC):

    @abstractmethod
    async def commit(self):
        ...
    
    @abstractmethod
    async def rollback(self):
        ...