from app.auth.application.commands.login import LoginCommand, LoginCommandHandler
from app.auth.application.commands.logout import LogoutCommand, LogoutCommandHandler
from app.auth.application.commands.refresh import RefreshCommand, RefreshCommandHandler
from app.common.application.mediator.registry import BaseCommandRegistry


# Registry for auth context
def registry_commands() -> BaseCommandRegistry:
    registry = BaseCommandRegistry()

    registry.register(LoginCommand, LoginCommandHandler)
    registry.register(LogoutCommand, LogoutCommandHandler)
    registry.register(RefreshCommand, RefreshCommandHandler)

    return registry
