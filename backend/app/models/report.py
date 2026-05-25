from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Integer, String

from app.database import Base


class Report(Base):
    __tablename__ = 'report'

    id = Column(Integer, primary_key=True)

    task_id = Column(String, unique=True, index=True)
    status = Column(String, default='Pending')

    title = Column(String, nullable=True)
    file_path = Column(String, nullable=True)
    
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
