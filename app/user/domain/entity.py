from dataclasses import dataclass, field

from app.common.domain.entity import Entity
from app.common.domain.vo import TimeObject
from app.user.domain.events import UserCreatedEvent
from app.user.domain.vo import Email, UserID
from app.user.domain.vo import UserRole


@dataclass
class User(Entity[UserID]):
    """
    Attributes:
    name - The user name
    email - User email
    roles - Roles for user
    creator_id - An user who create this user
    """

    username: str
    email: Email
    roles: list[UserRole] = field(default_factory=lambda: [UserRole.USER])

    creator_id: UserID = field(kw_only=True)

    @classmethod
    def create(cls, username: str, email: Email, creator_id: UserID) -> "User":
        user = cls(
            id=UserID(),
            username=username,
            email=email,
            creator_id=creator_id,
        )
        user._registry_event(UserCreatedEvent(user.id, creator_id))
        return user

    def add_role(self, role: UserRole):
        if role in self.roles:
            return
        self.roles.append(role)
        self.updated_at = TimeObject()
