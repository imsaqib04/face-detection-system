import io
import logging
import uuid

from PIL import Image

from app.config import get_settings
from app.processing.face_detector import FaceDetector
from app.processing.roi_extractor import extract_roi
from app.processing.frame_annotator import annotate_frame, encode_frame_to_jpeg
from app.repositories.roi_repository import ROIRepository
from app.models.schemas import ROIRecordCreate
from app.core.exceptions import InvalidFrameError, FrameTooLargeError

logger = logging.getLogger(__name__)
settings = get_settings()


class StreamService:
    def __init__(self, roi_repository: ROIRepository):
        self._repo = roi_repository

    async def process_frame(
        self,
        frame_bytes: bytes,
        client_id: str,
        detector: FaceDetector,
    ) -> bytes:
        # Step 1: Size validation
        if len(frame_bytes) > settings.MAX_FRAME_SIZE_BYTES:
            raise FrameTooLargeError(
                f"Frame size {len(frame_bytes)} bytes exceeds "
                f"limit of {settings.MAX_FRAME_SIZE_BYTES} bytes"
            )

        # Step 2: Decode frame
        try:
            image = Image.open(io.BytesIO(frame_bytes))
            image.load()
        except Exception as e:
            raise InvalidFrameError(f"Cannot decode image: {e}") from e

        # Step 3: Detect face
        detection = detector.detect(image)

        # Step 4: Extract ROI
        roi = extract_roi(detection)

        # Step 5: Persist ROI (only when face detected)
        if roi is not None:
            frame_id = str(uuid.uuid4())
            await self._repo.create(
                ROIRecordCreate(
                    frame_id=frame_id,
                    x=roi.x,
                    y=roi.y,
                    width=roi.width,
                    height=roi.height,
                    confidence=roi.confidence,
                )
            )

        # Step 6: Annotate frame
        annotated = annotate_frame(image, roi)

        # Step 7: Encode and return
        return encode_frame_to_jpeg(annotated)
