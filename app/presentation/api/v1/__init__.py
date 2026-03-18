from fastapi import APIRouter

from ..healthcheck import router as health_router
from .user.routers import router as user_router
from .auth.routers import router as auth_router

router = APIRouter()

router.include_router(health_router, prefix="", tags=["Healtcheck"])
router.include_router(user_router, prefix="/users", tags=["User"])
router.include_router(auth_router, prefix="/auth", tags=["Auth"])
