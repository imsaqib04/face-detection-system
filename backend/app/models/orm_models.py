from datetime import datetime, timezone
from sqlalchemy import Column, Integer, Float, DateTime, String, Index
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class ROIRecord(Base):
    __tablename__ = "roi_records"

    id = Column(Integer, primary_key=True, autoincrement=True)
    frame_id = Column(String(64), nullable=False, index=True)
    x = Column(Integer, nullable=False)
    y = Column(Integer, nullable=False)
    width = Column(Integer, nullable=False)
    height = Column(Integer, nullable=False)
    confidence = Column(Float, nullable=False, default=0.0)
    timestamp = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    __table_args__ = (
        Index("idx_roi_timestamp", "timestamp"),
        Index("idx_roi_frame_id", "frame_id"),
    )

    def __repr__(self) -> str:
        return (
            f"<ROIRecord id={self.id} frame={self.frame_id} "
            f"box=({self.x},{self.y},{self.width},{self.height})>"
        )
