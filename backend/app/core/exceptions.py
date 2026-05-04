class FaceDetectionError(Exception):
    """Base exception for face detection pipeline errors."""


class InvalidFrameError(FaceDetectionError):
    """Raised when a frame cannot be decoded."""


class FrameTooLargeError(FaceDetectionError):
    """Raised when a frame exceeds the configured size limit."""


class StreamConnectionError(FaceDetectionError):
    """Raised on WebSocket connection failures."""
