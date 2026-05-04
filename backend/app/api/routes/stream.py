import logging
import uuid

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends

from app.processing.face_detector import FaceDetector
from app.services.stream_service import StreamService
from app.streaming.websocket_manager import connection_manager
from app.api.dependencies import get_stream_service
from app.core.exceptions import InvalidFrameError, FrameTooLargeError

logger = logging.getLogger(__name__)
router = APIRouter()

_face_detector = FaceDetector(min_detection_confidence=0.5)


@router.websocket("/stream")
async def video_stream_endpoint(
    websocket: WebSocket,
    stream_service: StreamService = Depends(get_stream_service),
):
    client_id = str(uuid.uuid4())
    connected = await connection_manager.connect(client_id, websocket)

    if not connected:
        return

    logger.info("Stream session started for client %s", client_id)

    try:
        while True:
            raw_data = await websocket.receive_bytes()

            try:
                processed_frame_bytes = await stream_service.process_frame(
                    frame_bytes=raw_data,
                    client_id=client_id,
                    detector=_face_detector,
                )
                await connection_manager.send_bytes(client_id, processed_frame_bytes)

            except FrameTooLargeError as e:
                logger.warning("Frame too large from client %s: %s", client_id, e)
                await websocket.send_json({"error": "frame_too_large", "detail": str(e)})

            except InvalidFrameError as e:
                logger.warning("Invalid frame from client %s: %s", client_id, e)
                await websocket.send_json({"error": "invalid_frame", "detail": str(e)})

    except WebSocketDisconnect:
        logger.info("Client %s disconnected cleanly.", client_id)

    except Exception as e:
        logger.error("Unexpected error for client %s: %s", client_id, e, exc_info=True)

    finally:
        await connection_manager.disconnect(client_id)
        logger.info("Stream session cleaned up for client %s", client_id)
