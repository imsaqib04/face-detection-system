import pytest
from app.processing.face_detector import RawDetection
from app.processing.roi_extractor import extract_roi


def make_detection(x=100, y=80, w=120, h=140, conf=0.92):
    return RawDetection(x=x, y=y, width=w, height=h, confidence=conf)


def test_valid_detection_produces_roi():
    det = make_detection()
    roi = extract_roi(det)
    assert roi is not None
    assert roi.x == 100
    assert roi.y == 80
    assert roi.width == 120
    assert roi.height == 140
    assert roi.confidence == 0.92


def test_none_detection_returns_none():
    assert extract_roi(None) is None


def test_zero_width_returns_none():
    assert extract_roi(make_detection(w=0)) is None


def test_zero_height_returns_none():
    assert extract_roi(make_detection(h=0)) is None


def test_x2_y2_properties():
    roi = extract_roi(make_detection(x=10, y=20, w=100, h=150))
    assert roi.x2 == 110
    assert roi.y2 == 170
