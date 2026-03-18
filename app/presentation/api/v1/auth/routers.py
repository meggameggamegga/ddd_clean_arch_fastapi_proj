from fastapi import APIRouter, Response, status
from dishka.integrations.fastapi import FromDishka, inject

from app.auth.application.commands.login import LoginCommand
from app.auth.application.commands.logout import LogoutCommand
from app.auth.application.commands.refresh import RefreshCommand
from app.common.application.mediator.mediator import Mediator
from app.presentation.api.dependencies import CurrentUserCredsDep
from app.presentation.api.v1.auth.schemas import (
    LoginRequestSchema,
    LoginResponseSchema,
    RefreshRequestSchema,
)

router = APIRouter()


@router.post("/login", description="Аутентификация пользователя", status_code=status.HTTP_200_OK)
@inject
async def login_user(
    data: LoginRequestSchema,
    mediator: FromDishka[Mediator],
) -> LoginResponseSchema:
    auth_tokens = await mediator.send(LoginCommand(data.email))
    return LoginResponseSchema.from_entity(auth_tokens)


@router.post(
    "/refresh",
    description="Обновить access токен с помощью refresh токена",
    status_code=status.HTTP_200_OK,
)
@inject
async def refresh_token(
    data: RefreshRequestSchema,
    mediator: FromDishka[Mediator],
) -> LoginResponseSchema:
    auth_tokens = await mediator.send(RefreshCommand(data.refresh_token))
    return LoginResponseSchema.from_entity(auth_tokens)


@router.post("/logout", description="", status_code=status.HTTP_200_OK)
@inject
async def logout_user(
    current_user_creds: CurrentUserCredsDep,
    mediator: FromDishka[Mediator],
) -> Response:
    await mediator.send(LogoutCommand(current_user_creds.credentials))
    return Response(status_code=status.HTTP_200_OK)
