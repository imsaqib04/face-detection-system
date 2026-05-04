import { useRef, useState, useCallback, useEffect } from "react";

const WS_URL = process.env.REACT_APP_WS_URL || "ws://localhost:8000/api/v1/stream";
const RECONNECT_DELAY_MS = 3000;
const MAX_RECONNECT_ATTEMPTS = 5;

export function useWebSocket() {
  const wsRef = useRef(null);
  const reconnectCountRef = useRef(0);
  const onMessageRef = useRef(null);
  const [status, setStatus] = useState("disconnected");

  const connect = useCallback(() => {
    if (wsRef.current?.readyState === WebSocket.OPEN) return;

    const ws = new WebSocket(WS_URL);
    ws.binaryType = "arraybuffer";
    wsRef.current = ws;

    ws.onopen = () => {
      setStatus("connected");
      reconnectCountRef.current = 0;
      console.info("[WS] Connected to stream server");
    };

    ws.onmessage = (event) => {
      if (onMessageRef.current) {
        onMessageRef.current(event);
      }
    };

    ws.onerror = (err) => {
      setStatus("error");
      console.error("[WS] Error:", err);
    };

    ws.onclose = (event) => {
      setStatus("disconnected");
      console.warn("[WS] Disconnected. Code:", event.code);
      if (
        event.code !== 1000 &&
        reconnectCountRef.current < MAX_RECONNECT_ATTEMPTS
      ) {
        reconnectCountRef.current += 1;
        console.info(`[WS] Reconnect attempt ${reconnectCountRef.current}/${MAX_RECONNECT_ATTEMPTS}...`);
        setTimeout(connect, RECONNECT_DELAY_MS);
      }
    };
  }, []);

  const disconnect = useCallback(() => {
    reconnectCountRef.current = MAX_RECONNECT_ATTEMPTS;
    wsRef.current?.close(1000, "User disconnected");
  }, []);

  const sendFrame = useCallback((frameBlob) => {
    if (wsRef.current?.readyState === WebSocket.OPEN) {
      wsRef.current.send(frameBlob);
    }
  }, []);

  const setOnMessage = useCallback((handler) => {
    onMessageRef.current = handler;
  }, []);

  useEffect(() => {
    return () => { disconnect(); };
  }, [disconnect]);

  return { wsRef, status, connect, disconnect, sendFrame, setOnMessage };
}
