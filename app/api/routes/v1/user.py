import uuid

from db.session import get_session
from fastapi import APIRouter, Depends, Query
from fastapi.exceptions import HTTPException
from models.user import User
from schemas.user import PaginatedUsers
from sqlmodel import Session, func, select

router = APIRouter()


@router.get("/list", response_model=PaginatedUsers)
def list_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, le=100),
    session: Session = Depends(get_session),
):
    offset = (page - 1) * page_size

    total = session.exec(select(func.count()).select_from(User)).one()

    users = session.exec(select(User).offset(offset).limit(page_size)).all()

    return {
        "total": total,
        "current_page": page,
        "page_size": page_size,
        "has_next": offset + page_size < total,
        "has_previous": page > 1,
        "users": users,
    }


@router.get("/{user_id}")
def get_user(
    user_id: uuid.UUID,
    session: Session = Depends(get_session),
):
    user = session.exec(select(User).where(User.id == user_id)).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
