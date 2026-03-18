from dataclasses import dataclass
from uuid import UUID

from app.common.application.dto import DTO
from app.user.domain.vo import UserID, UserRole


@dataclass
class CurrentUser(DTO):
    user_id: UserID
    roles:list[UserRole]
