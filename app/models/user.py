import uuid
from datetime import datetime
from typing import Optional

from .base import BaseModelMixin
from sqlmodel import Field


class User(BaseModelMixin, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True, index=True)
    username: str = Field(unique=True, index=True)
    email: str = Field(unique=True, index=True)
    password: str = Field(nullable=False, min_length=8)

    user_timezone: str = Field(default="UTC")

    last_login_at: Optional[datetime]
    last_login_medium: Optional[str]
    last_login_ip: Optional[str]
    last_login_uagent: Optional[str]
    is_password_autoset: bool = False
