from datetime import datetime, timedelta
from typing import Any

import bcrypt
import jwt

from app.core.config import settings


def hash_password(password: str) -> str:
    salt: bytes = bcrypt.gensalt()
    hashed: bytes = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"), hashed_password.encode("utf-8")
    )


def create_access_token(
    username: str, user_id: int, expires_delta: timedelta | None = None
) -> str:
    payload: dict[str, Any] = {
        "sub": str(user_id),  # ensures sub is always a string
        "username": username,
    }

    expire: datetime = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    payload.update({"exp": int(expire.timestamp())})  # exp should be an int timestamp

    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def create_refresh_token(user_id: int, expires_delta: timedelta | None = None) -> str:
    payload: dict[str, Any] = {
        "user_id": str(user_id),
        "exp": int(
            (datetime.utcnow() + (expires_delta or timedelta(days=7))).timestamp()
        ),
    }

    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> dict[str, Any]:
    return jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
