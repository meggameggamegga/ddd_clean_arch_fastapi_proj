import pytest

from app.auth.domain.entity import AuthToken
from app.auth.domain.vo import AccessToken, RefreshToken, TokenID
from app.common.domain.vo import TimeObject
from app.user.domain.vo import UserID


class TestAuthDomain:

    @pytest.fixture
    def auth_token(self) -> AuthToken:
        return AuthToken(
            id=TokenID(),
            user_id=UserID(),
            access_token=AccessToken("access_token_value", expire_at=TimeObject()),
            refresh_token=RefreshToken("refresh_token_value", expire_at=TimeObject()),
            is_revoked=False,
        )

    def test_auth_token_create_success(self):
        AuthToken(
            id=TokenID(),
            user_id=UserID(),
            access_token=AccessToken("access_token_value", expire_at=TimeObject()),
            refresh_token=RefreshToken("refresh_token_value", expire_at=TimeObject()),
            is_revoked=False,
        )
        assert True

    def test_auth_token_revoke_success(self, auth_token: AuthToken):
        auth_token.revoke()
        assert auth_token.is_revoked == True

    def test_auth_token_update_access_token_success(self, auth_token: AuthToken):
        access_token = AccessToken("example_value", TimeObject())
        auth_token.update_access_token(access_token)
        assert auth_token.access_token == access_token
