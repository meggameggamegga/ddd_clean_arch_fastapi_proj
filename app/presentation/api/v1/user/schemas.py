from uuid import UUID

from pydantic import BaseModel

from app.user.domain.entity import User


class CreateUserRequestSchema(BaseModel):
    email: str
    username: str


class CreateUserResponseSchema(BaseModel):
    id: UUID
    email: str
    username: str

    @classmethod
    def from_entity(cls, entity: User):
        return cls(id=entity.id.as_generic(), username=entity.username, email=str(entity.email))


class AddUserRoleRequestSchema(BaseModel):
    role: str


class GetMeResponseSchema(BaseModel):
    id: UUID
    username: str | None
    email: str

    @classmethod
    def from_entity(cls, entity: User):
        return cls(id=entity.id.as_generic(), username=entity.username, email=str(entity.email))
