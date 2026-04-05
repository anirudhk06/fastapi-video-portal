import uuid
from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class TimeAuditedMixin:
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc), nullable=False
    )


class UserAuditedMixin:
    created_by: uuid.UUID = Field(nullable=True)
    updated_by: uuid.UUID = Field(nullable=True)


class BaseModelMixin(SQLModel, TimeAuditedMixin, UserAuditedMixin):
    pass
