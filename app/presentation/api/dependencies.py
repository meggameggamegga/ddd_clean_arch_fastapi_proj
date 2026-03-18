from typing import Annotated

from dishka.integrations.fastapi import inject, FromDishka
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.auth.application.dto import CurrentUser
from app.auth.infra.services import JWTService
from app.user.domain.vo import UserID


bearer = HTTPBearer(auto_error=True, scheme_name="Bearer")

CurrentUserCredsDep = Annotated[HTTPAuthorizationCredentials, Depends(bearer)]


@inject
def get_current_user(
    creds: CurrentUserCredsDep,
    jwt_service: FromDishka[JWTService],
) -> CurrentUser:
    access_token = creds.credentials
    payload = jwt_service.decode_access_token(access_token)
    return CurrentUser(user_id=UserID(payload["sub"]), roles=payload["roles"])


CurrentUserDep = Annotated[CurrentUser, Depends(get_current_user)]
