from typing import List
from uuid import UUID

from sqlalchemy import ARRAY, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.common.domain.vo import TimeObject
from app.common.infra.db.models import Base, TimestampMixin
from app.user.domain.entity import User
from app.user.domain.vo import Email, UserID, UserRole


class UserModel(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True, nullable=False)
    username: Mapped[str] = mapped_column(nullable=False)
    roles: Mapped[List[str]] = mapped_column(ARRAY(String), nullable=False)

    creator_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))

    @classmethod
    def from_entity(cls, user: User) -> "UserModel":
        return cls(
            id=user.id.value,
            email=str(user.email),
            username=user.username,
            roles=user.roles,
            creator_id=user.creator_id.value,
            created_at=user.created_at.as_generic(),
            updated_at=user.updated_at.as_generic(),
        )

    def to_entity(self) -> User:
        return User(
            id=UserID(self.id),
            email=Email(self.email),
            username=self.username,
            roles=[UserRole(role) for role in self.roles],
            creator_id=UserID(self.creator_id),
            created_at=TimeObject(self.created_at),
            updated_at=TimeObject(self.updated_at),
        )
