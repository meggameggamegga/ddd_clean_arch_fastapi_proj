from dataclasses import dataclass
import enum

from app.common.domain.vo import BaseID, ValueObject


class UserRole(str, enum.Enum):
    USER = "USER"
    ADMIN = "ADMIN"


class UserID(BaseID):

    def __eq__(self, other: "UserID"):
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)


@dataclass(frozen=True)
class Email(ValueObject[str]):
    value: str

    def validate(self):
        if not self.value or not self.value.strip():
            raise ValueError("Email cannot be empty")
        if "@" not in self.value or "." not in self.value:
            raise ValueError("Invalid email format")
        object.__setattr__(self, "value", self.value.lower().strip())

    def __hash__(self) -> int:
        return hash(self.value)

    def __str__(self) -> str:
        return self.value
