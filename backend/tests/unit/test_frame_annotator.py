import pytest
import numpy as np
from PIL import Image
from app.processing.frame_annotator import annotate_frame, encode_frame_to_jpeg
from app.processing.roi_extractor import ROIData


def blank_image(w=320, h=240):
    return Image.fromarray(np.zeros((h, w, 3), dtype=np.uint8), mode="RGB")


def test_annotate_with_roi_returns_image():
    roi = ROIData(x=50, y=40, width=100, height=120, confidence=0.88)
    result = annotate_frame(blank_image(), roi)
    assert isinstance(result, Image.Image)


def test_annotate_without_roi_returns_image():
    result = annotate_frame(blank_image(), None)
    assert isinstance(result, Image.Image)


def test_annotate_does_not_mutate_original():
    original = blank_image()
    original_data = list(original.getdata())
    roi = ROIData(x=10, y=10, width=50, height=50, confidence=0.9)
    annotate_frame(original, roi)
    assert list(original.getdata()) == original_data


def test_encode_produces_valid_jpeg():
    img = blank_image()
    result = encode_frame_to_jpeg(img)
    assert isinstance(result, bytes)
    assert len(result) > 0
    assert result[:2] == b"\xff\xd8"
