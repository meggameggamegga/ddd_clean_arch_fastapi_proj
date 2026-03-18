from app.common.application.exceptions import AppError


class DomainError(AppError):
    """Base domain error"""

    @property
    def message(self):
        return "An domain error occurred"
