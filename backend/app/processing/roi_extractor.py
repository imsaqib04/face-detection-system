from dataclasses import dataclass
from typing import Optional

from app.processing.face_detector import RawDetection


@dataclass(frozen=True)
class ROIData:
    x: int
    y: int
    width: int
    height: int
    confidence: float

    @property
    def x2(self) -> int:
        return self.x + self.width

    @property
    def y2(self) -> int:
        return self.y + self.height

    def to_dict(self) -> dict:
        return {
            "x": self.x,
            "y": self.y,
            "width": self.width,
            "height": self.height,
            "confidence": self.confidence,
        }


def extract_roi(detection: Optional[RawDetection]) -> Optional[ROIData]:
    if detection is None:
        return None
    if detection.width <= 0 or detection.height <= 0:
        return None
    return ROIData(
        x=detection.x,
        y=detection.y,
        width=detection.width,
        height=detection.height,
        confidence=detection.confidence,
    )
