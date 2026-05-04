import logging

from fastapi import APIRouter, Depends, Query, HTTPException

from app.services.roi_service import ROIService
from app.models.schemas import ROIListResponse
from app.api.dependencies import get_roi_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/roi", response_model=ROIListResponse)
async def get_roi_data(
    limit: int = Query(default=50, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    roi_service: ROIService = Depends(get_roi_service),
):
    try:
        records, total = await roi_service.get_roi_records(limit=limit, offset=offset)
        return ROIListResponse(
            total=total,
            limit=limit,
            offset=offset,
            records=records,
        )
    except Exception as e:
        logger.error("Failed to retrieve ROI records: %s", e, exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to retrieve ROI data")
