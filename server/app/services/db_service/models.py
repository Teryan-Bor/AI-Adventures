from .database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy import Text, DateTime, func
from datetime import datetime

class Story(Base):
    __tablename__ = "stories"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    character_name: Mapped[str] = mapped_column()
    genre: Mapped[str] = mapped_column()
    world: Mapped[str] = mapped_column()
    mood: Mapped[str] = mapped_column()
    description: Mapped[str] = mapped_column(Text)
    steps: Mapped[int] = mapped_column()
    title: Mapped[str] = mapped_column()
    pages: Mapped[list[str]] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now()) 