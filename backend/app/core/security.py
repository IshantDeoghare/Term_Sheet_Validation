from datetime import datetime, timedelta
from typing import Any
from jose import JWTError, jwt

from app.core.config import settings

ALGORITHM = 'HS256'

def create_access_token(subject: str, expires_delta: int | None = None) -> str:
    expire = datetime.utcnow() + timedelta(minutes=expires_delta or settings.jwt_access_token_expire_minutes)
    payload: dict[str, Any] = {'sub': subject, 'exp': expire}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict[str, Any]:
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[ALGORITHM])
        return payload
    except JWTError as exc:
        raise ValueError('Invalid authentication token') from exc
