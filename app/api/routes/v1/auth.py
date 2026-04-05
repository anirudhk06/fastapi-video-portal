from datetime import datetime, timezone

from core.security import (
    create_access_token,
    create_refresh_token,
    hash_password,
    verify_password,
)
from db.session import get_session
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from models.user import User
from schemas.auth import SignIn, SignUp
from sqlmodel import Session, select
from utils.ip_address import get_client_agent, get_client_ip

router = APIRouter()


@router.post("/sign-up", response_model=User, status_code=201)
def sign_up(payload: SignUp, session: Session = Depends(get_session)):
    is_exists = session.exec(
        select(User).where(
            (User.email == payload.email) | (User.username == payload.username)
        )
    ).first()
    if is_exists:
        raise HTTPException(status_code=400, detail="email or username already exists")

    user = User(
        username=payload.username,
        email=payload.email,
        password=hash_password(payload.password),
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    del user.password
    return user


@router.post("/sign-in")
def sign_in(payload: SignIn, request: Request, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email == payload.email)).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(payload.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    user.last_login_at = datetime.now(timezone.utc)
    user.last_login_ip = get_client_ip(request)
    user.last_login_uagent = get_client_agent(request)
    user.last_login_medium = "email"
    session.add(user)
    session.commit()
    session.refresh(user)

    return JSONResponse(
        content=jsonable_encoder(
            {
                "access_token": create_access_token(user.id),
                "refresh_token": create_refresh_token(user.id),
                "user": user.model_dump(exclude={"password"}),
            }
        )
    )


@router.get("/me")
def me(): ...
