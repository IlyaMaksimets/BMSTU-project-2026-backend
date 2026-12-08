from .base import Base
import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean, String, Integer, ForeignKey, DateTime, ARRAY, Float
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nickname: Mapped[str] = mapped_column(String(200))
    name: Mapped[str] = mapped_column(String(200))
    second_name: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    third_name: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    login: Mapped[str] = mapped_column(String(200), unique=True)
    password: Mapped[str] = mapped_column(String(200))
    settings_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("settings.id"))
    staff: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)

    settings: Mapped["Settings"] = relationship(back_populates="user")
    projects: Mapped[List["Project"]] = relationship(back_populates="founder")
    rights: Mapped[List["Rights"]] = relationship(back_populates="user")