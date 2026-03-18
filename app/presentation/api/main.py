from contextlib import asynccontextmanager
import logging
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI
import uvicorn

from app.common.infra.di import _init_container


from app.presentation.api.errors import setup_error_handlers
from app.presentation.api.v1 import router as v1_router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    yield

    container = app.state["dishka_container"]
    await container.close()


def init_app() -> FastAPI:
    app = FastAPI(
        title="Simple Auth User service",
        description="Make on DDD and Clean Arch",
        lifespan=lifespan,
        swagger_ui_parameters={"persistAuthorization": True, "tryItOutEnabled": True},
    )
    app.include_router(v1_router, prefix="/v1")
    setup_error_handlers(app)
    return app


def create_app():
    app = init_app()
    container = _init_container()
    setup_dishka(container, app)
    return app


