from .base import Base
import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean, String, Integer, ForeignKey, DateTime, JSON, Float
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Arrow(Base):
    __tablename__ = "arrows"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    element_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("elements.id"))
    type: Mapped[str] = mapped_column(String(100))
    coordinates: Mapped[List[float]] = mapped_column(JSON)

    # Relationships
    element: Mapped["Element"] = relationship(back_populates="arrows")