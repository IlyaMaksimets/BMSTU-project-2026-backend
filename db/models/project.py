from .base import Base
import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean, String, Integer, ForeignKey, DateTime, ARRAY, Float
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Project(Base):
    __tablename__ = "projects"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    founder_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    name: Mapped[str] = mapped_column(String(200))
    is_private: Mapped[bool] = mapped_column(Boolean, default=False)

    # Relationships
    founder: Mapped["User"] = relationship(back_populates="projects")
    rights: Mapped[List["Rights"]] = relationship(back_populates="project")
    schemes: Mapped[List["Scheme"]] = relationship(back_populates="project")