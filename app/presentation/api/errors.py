import logging

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.auth.domain.exceptions import AuthTokenError
from app.auth.infra.exceptions import InvalidAccessTokenError, InvalidRefreshTokenError
from app.common.application.exceptions import AppError
from app.user.domain.exceptions import (
    UserAlreadyExistError,
    UserNotFoundError,
    UserPermissionError,
)


logger = logging.getLogger(__name__)


def setup_error_handlers(app: FastAPI) -> None:

    def _error_mapper(error: AppError) -> int:
        _error_map: dict = {
            UserNotFoundError: status.HTTP_404_NOT_FOUND,
            UserAlreadyExistError: status.HTTP_409_CONFLICT,
            UserPermissionError: status.HTTP_400_BAD_REQUEST,
            AuthTokenError: status.HTTP_401_UNAUTHORIZED,
            InvalidAccessTokenError: status.HTTP_401_UNAUTHORIZED,
            InvalidRefreshTokenError: status.HTTP_401_UNAUTHORIZED,
        }
        return _error_map.get(type(error), status.HTTP_400_BAD_REQUEST)

    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, error: AppError) -> JSONResponse:
        status_code = _error_mapper(error)
        return JSONResponse(
            content={"message": error.message},
            status_code=status_code,
        )

    @app.exception_handler(ValueError)
    async def value_exception_handler(request, exc: ValueError) -> JSONResponse:
        return JSONResponse(
            content={"message": str(exc)},
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        )

    @app.exception_handler(Exception)
    async def unexpected_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.exception(
            "Unexpected error method=%s url=%s",
            request.method,
            request.url.path,
        )
        return JSONResponse(
            content={"message": "Unexpected error occurred. Try again later"},
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
