from dataclasses import dataclass

from app.common.domain.exceptions import DomainError
from app.user.domain.vo import UserID


class UserError(DomainError):
    """Base user error"""

    @property
    def message(self):
        return "An unexpected user error occurred"


class UserNotFoundError(UserError):
    user_id: UserID

    @property
    def message(self) -> str:
        return f"User with {str(self.user_id)} not found"


class UserAlreadyExistError(UserError):

    @property
    def message(self) -> str:
        return "User already exist"


class UserPermissionError(UserError):

    @property
    def message(self):
        return "No permission"
