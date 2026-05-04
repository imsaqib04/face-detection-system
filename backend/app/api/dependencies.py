from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from app.models.database import get_session
from app.repositories.roi_repository import ROIRepository
from app.services.stream_service import StreamService
from app.services.roi_service import ROIService


async def get_roi_repository(
    session: AsyncSession = Depends(get_session),
) -> ROIRepository:
    return ROIRepository(session)


async def get_stream_service(
    repo: ROIRepository = Depends(get_roi_repository),
) -> StreamService:
    return StreamService(roi_repository=repo)


async def get_roi_service(
    repo: ROIRepository = Depends(get_roi_repository),
) -> ROIService:
    return ROIService(roi_repository=repo)
