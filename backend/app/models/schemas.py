from datetime import datetime
from typing import List
from pydantic import BaseModel, Field, ConfigDict


class ROIRecordCreate(BaseModel):
    frame_id: str = Field(..., max_length=64)
    x: int = Field(..., ge=0)
    y: int = Field(..., ge=0)
    width: int = Field(..., gt=0)
    height: int = Field(..., gt=0)
    confidence: float = Field(..., ge=0.0, le=1.0)


class ROIRecordResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    frame_id: str
    x: int
    y: int
    width: int
    height: int
    confidence: float
    timestamp: datetime


class ROIListResponse(BaseModel):
    total: int
    limit: int
    offset: int
    records: List[ROIRecordResponse]
