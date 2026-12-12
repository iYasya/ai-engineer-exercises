"""ORM models, consistent with the Document Management API domain model.

The columns are given. Constraints and indexes are yours: add them here, then let
`alembic revision --autogenerate` pick them up and review the result by hand.
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Any, Literal

from sqlalchemy import ForeignKey, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from document_data.db import Base

DocumentStatus = Literal["pending", "processed", "failed"]


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(320), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    documents: Mapped[list[Document]] = relationship(back_populates="owner")


class Document(Base):
    __tablename__ = "documents"
    # Reload server-generated values (updated_at) right after INSERT/UPDATE: reading an
    # expired attribute later would need lazy IO, which async SQLAlchemy forbids.
    __mapper_args__ = {"eager_defaults": True}
    # TODO: __table_args__ with
    #   - a composite B-tree index for "owner's documents, newest first" (owner_id, created_at),
    #   - a GIN index on the JSONB column for `@>` search,
    #   - a CHECK constraint on `status`, and a unique constraint if the design needs one.

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    owner_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(String(2000))
    filename: Mapped[str] = mapped_column(String(255))
    content_type: Mapped[str] = mapped_column(String(127))
    size_bytes: Mapped[int]
    storage_key: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(16), default="pending")  # DocumentStatus
    word_count: Mapped[int | None]  # filled by background processing
    # `metadata` is reserved by Declarative, so the attribute is `meta`, the column `metadata`.
    meta: Mapped[dict[str, Any]] = mapped_column("metadata", JSONB, default=dict)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())

    owner: Mapped[User] = relationship(back_populates="documents")
