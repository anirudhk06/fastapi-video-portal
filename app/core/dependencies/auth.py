# app/core/deps/auth.py

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_access_token, get_jti
from app.core.deps.db import get_db
from app.core.deps.cache import get_redis
from app.db.repositories.user_repo import UserRepository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

_401 = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
    redis: Redis = Depends(get_redis),
):
    try:
        user_id = decode_access_token(token)
    except JWTError:
        raise _401

    jti = get_jti(token)
    if await redis.get(f"blacklist:jti:{jti}"):
        raise _401

    user = await UserRepository(db).get_by_id(user_id)
    if user is None:
        raise _401
    return user


async def get_current_active_user(current_user=Depends(get_current_user)):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


async def get_optional_user(
    token: str | None = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
    redis: Redis = Depends(get_redis),
):
    if token is None:
        return None
    try:
        return await get_current_user(token=token, db=db, redis=redis)
    except HTTPException:
        return None
