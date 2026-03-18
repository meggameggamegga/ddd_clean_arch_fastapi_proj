from app.common.infra.exceptions import InfraError


class InvalidAccessTokenError(InfraError):

    @property
    def message(self):
        return "Access token not valid or expired"


class InvalidRefreshTokenError(InfraError):

    @property
    def message(self):
        return "Refresh token not valid or expired"
