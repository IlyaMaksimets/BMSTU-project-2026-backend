from .base import Base
import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean, String, Integer, ForeignKey, DateTime, ARRAY, Float
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

class UserProject(Base):
    __tablename__ = "users_projects"

    # Составной первичный ключ (так как это связующая таблица)
    users_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    projects_founder_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("projects.id"), primary_key=True)

    # Relationships (опционально, для удобного доступа к связанным объектам)
    user: Mapped["User"] = relationship()
    project: Mapped["Project"] = relationship()