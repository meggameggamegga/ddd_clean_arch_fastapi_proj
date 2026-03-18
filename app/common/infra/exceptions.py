from app.common.application.exceptions import AppError


class InfraError(AppError):

    @property
    def message(self):
        return "An infra unexpected error occurred"
