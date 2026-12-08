from .base import Base
import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean, String, Integer, ForeignKey, DateTime, ARRAY, Float
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    publication_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("publications.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    text: Mapped[str] = mapped_column(String(1000))

    # Relationships
    publication: Mapped["Publication"] = relationship(back_populates="comments")