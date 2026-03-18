from app.common.domain.exceptions import DomainError


class AuthTokenError(DomainError):

    @property
    def message(self):
        return "Auth token is not valid or expired"
