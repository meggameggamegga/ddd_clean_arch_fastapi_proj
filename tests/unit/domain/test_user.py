from uuid import uuid4

import pytest

from app.user.domain.entity import User
from app.user.domain.vo import Email, UserID, UserRole


class TestUserDomain:

    @pytest.fixture
    def simple_user(self):
        user = User(
            id=UserID(),
            email=Email("example@domain.com"),
            username="username",
            creator_id=UserID(),
        )
        return user

    def test_email_vo_success(self):
        value = "exmaple@domain.com"
        email = Email(value)
        assert isinstance(email, Email)
        assert email.value == value

    def test_email_vo_error(self):
        value = "wrong123mail.com"
        with pytest.raises(ValueError):
            Email(value)

    def test_user_id_vo_success(self):
        user_id = uuid4()
        userId = UserID(user_id)
        assert isinstance(userId, UserID)
        assert userId.as_generic() == user_id

    def test_create_user_success(self):
        user = User.create(
            username="user_name", email=Email("example@domain.com"), creator_id=UserID()
        )
        assert isinstance(user.id, UserID)
        assert user.username == "user_name"
        assert isinstance(user.email, Email)
        assert user.email.value == "example@domain.com"
        assert isinstance(user.creator_id, UserID)
        assert len(user.roles) == 1
        assert user.roles == [UserRole.USER]

    def test_add_user_role_success(self, simple_user: User):
        simple_user.add_role(UserRole.ADMIN)

        assert len(simple_user.roles) == 2
        assert simple_user.roles == [UserRole.USER, UserRole.ADMIN]


    