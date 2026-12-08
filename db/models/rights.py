from .base import Base
import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean, String, Integer, ForeignKey, DateTime, ARRAY, Float
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Rights(Base):
    __tablename__ = "rights"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("projects.id"))
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"))
    change_info: Mapped[bool] = mapped_column(Boolean, default=False)
    invite_contributors: Mapped[bool] = mapped_column(Boolean, default=False)
    delete_project: Mapped[bool] = mapped_column(Boolean, default=False)
    manage_schemes: Mapped[bool] = mapped_column(Boolean, default=False)
    change_visibility: Mapped[bool] = mapped_column(Boolean, default=False)

    # Relationships
    project: Mapped["Project"] = relationship(back_populates="rights")
    user: Mapped["User"] = relationship(back_populates="rights")