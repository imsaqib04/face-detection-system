import logging
from dataclasses import dataclass
from typing import Optional

import mediapipe as mp
import numpy as np
from PIL import Image

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class RawDetection:
    x: int
    y: int
    width: int
    height: int
    confidence: float


class FaceDetector:
    def __init__(
        self,
        min_detection_confidence: float = 0.5,
        model_selection: int = 0,
    ):
        self._mp_face_detection = mp.solutions.face_detection
        self._detector = self._mp_face_detection.FaceDetection(
            min_detection_confidence=min_detection_confidence,
            model_selection=model_selection,
        )
        logger.info(
            "FaceDetector initialized with confidence=%.2f, model=%d",
            min_detection_confidence,
            model_selection,
        )

    def detect(self, image: Image.Image) -> Optional[RawDetection]:
        if image is None:
            logger.warning("Received None image in FaceDetector.detect()")
            return None

        rgb_image = image.convert("RGB")
        frame_width, frame_height = rgb_image.size
        frame_array = np.array(rgb_image, dtype=np.uint8)

        results = self._detector.process(frame_array)

        if not results.detections:
            logger.debug("No face detected in frame (%dx%d)", frame_width, frame_height)
            return None

        best = max(results.detections, key=lambda d: d.score[0])
        bbox = best.location_data.relative_bounding_box

        x = max(0, int(bbox.xmin * frame_width))
        y = max(0, int(bbox.ymin * frame_height))
        width = min(int(bbox.width * frame_width), frame_width - x)
        height = min(int(bbox.height * frame_height), frame_height - y)

        detection = RawDetection(
            x=x,
            y=y,
            width=width,
            height=height,
            confidence=round(float(best.score[0]), 4),
        )

        logger.debug(
            "Face detected: x=%d y=%d w=%d h=%d conf=%.4f",
            x, y, width, height, detection.confidence,
        )
        return detection

    def close(self):
        self._detector.close()
        logger.info("FaceDetector resources released.")
