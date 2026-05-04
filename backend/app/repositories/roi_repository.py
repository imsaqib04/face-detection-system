import logging
from typing import List, Tuple

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.orm_models import ROIRecord
from app.models.schemas import ROIRecordCreate

logger = logging.getLogger(__name__)


class ROIRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create(self, data: ROIRecordCreate) -> ROIRecord:
        record = ROIRecord(
            frame_id=data.frame_id,
            x=data.x,
            y=data.y,
            width=data.width,
            height=data.height,
            confidence=data.confidence,
        )
        self._session.add(record)
        await self._session.flush()
        await self._session.refresh(record)
        logger.debug("Saved ROI record id=%d for frame=%s", record.id, record.frame_id)
        return record

    async def get_all(self, limit: int = 50, offset: int = 0) -> Tuple[List[ROIRecord], int]:
        count_stmt = select(func.count()).select_from(ROIRecord)
        total_result = await self._session.execute(count_stmt)
        total = total_result.scalar_one()

        stmt = (
            select(ROIRecord)
            .order_by(ROIRecord.timestamp.desc())
            .limit(limit)
            .offset(offset)
        )
        result = await self._session.execute(stmt)
        records = list(result.scalars().all())
        return records, total

    async def get_by_frame_id(self, frame_id: str) -> List[ROIRecord]:
        stmt = select(ROIRecord).where(ROIRecord.frame_id == frame_id)
        result = await self._session.execute(stmt)
        return list(result.scalars().all())
