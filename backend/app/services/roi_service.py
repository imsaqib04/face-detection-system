import logging
from typing import List, Tuple

from app.repositories.roi_repository import ROIRepository
from app.models.schemas import ROIRecordResponse

logger = logging.getLogger(__name__)


class ROIService:
    def __init__(self, roi_repository: ROIRepository):
        self._repo = roi_repository

    async def get_roi_records(
        self,
        limit: int = 50,
        offset: int = 0,
    ) -> Tuple[List[ROIRecordResponse], int]:
        records, total = await self._repo.get_all(limit=limit, offset=offset)
        return [ROIRecordResponse.model_validate(r) for r in records], total
