import asyncio
import logging
from typing import Dict

from fastapi import WebSocket

from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


class ConnectionManager:
    def __init__(self):
        self._active_connections: Dict[str, WebSocket] = {}
        self._lock = asyncio.Lock()

    async def connect(self, client_id: str, websocket: WebSocket) -> bool:
        async with self._lock:
            if len(self._active_connections) >= settings.WS_MAX_CONNECTIONS:
                logger.warning(
                    "Connection rejected for client %s: max connections (%d) reached",
                    client_id,
                    settings.WS_MAX_CONNECTIONS,
                )
                await websocket.close(code=1008, reason="Max connections reached")
                return False

            await websocket.accept()
            self._active_connections[client_id] = websocket
            logger.info(
                "Client %s connected. Active connections: %d",
                client_id,
                len(self._active_connections),
            )
            return True

    async def disconnect(self, client_id: str) -> None:
        async with self._lock:
            if client_id in self._active_connections:
                del self._active_connections[client_id]
                logger.info(
                    "Client %s disconnected. Active connections: %d",
                    client_id,
                    len(self._active_connections),
                )

    async def send_bytes(self, client_id: str, data: bytes) -> None:
        ws = self._active_connections.get(client_id)
        if ws:
            try:
                await ws.send_bytes(data)
            except Exception as e:
                logger.error("Failed to send frame to client %s: %s", client_id, e)
                await self.disconnect(client_id)

    @property
    def connection_count(self) -> int:
        return len(self._active_connections)


connection_manager = ConnectionManager()
