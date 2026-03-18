from uuid import UUID

from fastapi import APIRouter, Depends, status
from dishka.integrations.fastapi import inject, FromDishka


from app.common.application.mediator.mediator import Mediator
from app.presentation.api.dependencies import CurrentUserDep
from app.presentation.api.v1.user.schemas import (
    AddUserRoleRequestSchema,
    CreateUserRequestSchema,
    CreateUserResponseSchema,
    GetMeResponseSchema,
)
from app.user.application.commands.add_user_role import AddUserRoleCommand
from app.user.application.commands.create_user import CreateUserCommand
from app.user.application.queries.get_me import GetMeQuery


router = APIRouter()


@router.post(
    "/create", description="Создать нового пользователя", status_code=status.HTTP_201_CREATED
)
@inject
async def create_user(
    data: CreateUserRequestSchema,
    current_user: CurrentUserDep,
    mediator: FromDishka[Mediator],
) -> CreateUserResponseSchema:
    user = await mediator.send(
        CreateUserCommand(email=data.email, username=data.username, current_user=current_user),
    )
    return CreateUserResponseSchema.from_entity(user)


@router.get("/me", description="Информация пользователя", status_code=status.HTTP_200_OK)
@inject
async def get_me(
    current_user: CurrentUserDep,
    mediator: FromDishka[Mediator],
) -> GetMeResponseSchema:
    user = await mediator.query(GetMeQuery(current_user))
    return GetMeResponseSchema.from_entity(user)


@router.post(
    "/{user_id}/roles",
    description="Добавить роль пользователю",
    status_code=status.HTTP_200_OK,
)
@inject
async def add_user_role(
    user_id: UUID,
    current_user: CurrentUserDep,
    data: AddUserRoleRequestSchema,
    mediator: FromDishka[Mediator],
) -> None:
    await mediator.send(
        AddUserRoleCommand(user_id=user_id, role=data.role, current_user=current_user)
    )
