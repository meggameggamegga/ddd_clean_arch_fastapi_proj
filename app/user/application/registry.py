from app.common.application.mediator.registry import (
    BaseCommandRegistry,
    BaseEventRegistry,
    BaseQueryRegistry,
)
from app.user.application.commands.add_user_role import (
    AddUserRoleCommand,
    AddUserRoleCommandHandler,
)
from app.user.application.commands.create_user import CreateUserCommand, CreateUserCommandHandler
from app.user.application.events.created import UserCreatedEventHandler
from app.user.application.queries.get_me import GetMeQuery, GetMeQueryHandler
from app.user.domain.events import UserCreatedEvent


def registry_commands() -> BaseCommandRegistry:
    registry = BaseCommandRegistry()

    registry.register(CreateUserCommand, CreateUserCommandHandler)
    registry.register(AddUserRoleCommand, AddUserRoleCommandHandler)

    return registry


def registry_queires() -> BaseQueryRegistry:
    registry = BaseQueryRegistry()

    registry.register(GetMeQuery, GetMeQueryHandler)

    return registry


def registry_events() -> BaseEventRegistry:
    registry = BaseEventRegistry()

    registry.register(UserCreatedEvent, [UserCreatedEventHandler])

    return registry
