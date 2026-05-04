import io
import logging
from typing import Optional

from PIL import Image, ImageDraw, ImageFont

from app.processing.roi_extractor import ROIData
from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

BOX_COLOR = (0, 255, 0)
BOX_WIDTH = 3
LABEL_COLOR = (0, 255, 0)
LABEL_BG_COLOR = (0, 0, 0)
LABEL_PADDING = 4
NO_FACE_COLOR = (255, 80, 80)


def annotate_frame(image: Image.Image, roi: Optional[ROIData]) -> Image.Image:
    annotated = image.copy().convert("RGB")
    draw = ImageDraw.Draw(annotated)

    if roi is None:
        _draw_no_face_banner(draw, annotated.size)
        return annotated

    x1, y1 = roi.x, roi.y
    x2, y2 = roi.x2, roi.y2

    for offset in range(BOX_WIDTH):
        draw.rectangle(
            [x1 - offset, y1 - offset, x2 + offset, y2 + offset],
            outline=BOX_COLOR,
        )

    label = f"Face {roi.confidence:.0%}"
    _draw_label(draw, label, x1, y1)

    return annotated


def _draw_label(draw: ImageDraw.Draw, text: str, x: int, y: int) -> None:
    font = ImageFont.load_default()
    bbox = draw.textbbox((x, y), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    label_y = y - text_height - LABEL_PADDING * 2
    if label_y < 0:
        label_y = y + LABEL_PADDING

    draw.rectangle(
        [
            x,
            label_y,
            x + text_width + LABEL_PADDING * 2,
            label_y + text_height + LABEL_PADDING * 2,
        ],
        fill=LABEL_BG_COLOR,
    )
    draw.text(
        (x + LABEL_PADDING, label_y + LABEL_PADDING),
        text,
        fill=LABEL_COLOR,
        font=font,
    )


def _draw_no_face_banner(draw: ImageDraw.Draw, size: tuple) -> None:
    width, height = size
    banner_height = 30
    draw.rectangle(
        [0, height - banner_height, width, height],
        fill=(50, 0, 0),
    )
    draw.text(
        (10, height - banner_height + 8),
        "No Face Detected",
        fill=NO_FACE_COLOR,
        font=ImageFont.load_default(),
    )


def encode_frame_to_jpeg(image: Image.Image, quality: int = None) -> bytes:
    quality = quality or settings.FRAME_QUALITY
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=quality, optimize=True)
    return buffer.getvalue()
