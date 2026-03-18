from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.common.infra.config import DbConfig
from app.common.infra.db.models import Base


def create_engine(config: DbConfig) -> AsyncEngine:
    async_engine = create_async_engine(url=config.url, echo=config.echo)
    return async_engine


def create_pool(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    async_session = async_sessionmaker(bind=engine, expire_on_commit=False, autoflush=False)
    return async_session


async def create_db(engine: AsyncEngine):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
