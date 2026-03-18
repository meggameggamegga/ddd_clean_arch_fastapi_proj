from dishka import AnyOf, Provider, Scope, provide

from app.user.application.commands.add_user_role import AddUserRoleCommandHandler
from app.user.application.commands.create_user import CreateUserCommandHandler
from app.user.application.queries.get_me import GetMeQueryHandler
from app.user.application.events.created import UserCreatedEventHandler
from app.user.domain.repository import BaseUserRepository
from app.user.infra.db.repository import SQLAlchemyUserRepository


class UserProvider(Provider):
    scope = Scope.REQUEST
    user_repository = provide(
        SQLAlchemyUserRepository,
        provides=AnyOf[BaseUserRepository, SQLAlchemyUserRepository],
    )

    # COMMANDS
    create_user = provide(CreateUserCommandHandler)
    add_user_role = provide(AddUserRoleCommandHandler)

    # QUERIES
    get_me = provide(GetMeQueryHandler)

    # EVENTS
    created_user = provide(UserCreatedEventHandler)
