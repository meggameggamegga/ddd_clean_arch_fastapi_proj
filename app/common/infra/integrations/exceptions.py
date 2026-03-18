from app.common.infra.exceptions import InfraError


class NotifyError(InfraError):

    @property
    def message(self):
        return "Unexpected notify error occurred"
