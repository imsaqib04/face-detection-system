import React, { useRef, useEffect, useCallback, useState } from "react";
import { useWebSocket } from "../hooks/useWebSocket";

const CAPTURE_INTERVAL_MS = 100;

export default function VideoStream() {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const displayCanvasRef = useRef(null);
  const captureIntervalRef = useRef(null);
  const [cameraActive, setCameraActive] = useState(false);
  const [error, setError] = useState(null);

  const { status, connect, disconnect, sendFrame, setOnMessage } = useWebSocket();

  useEffect(() => {
    setOnMessage((event) => {
      if (event.data instanceof ArrayBuffer) {
        const blob = new Blob([event.data], { type: "image/jpeg" });
        const url = URL.createObjectURL(blob);
        const img = new Image();
        img.onload = () => {
          const canvas = displayCanvasRef.current;
          if (!canvas) return;
          const ctx = canvas.getContext("2d");
          canvas.width = img.width;
          canvas.height = img.height;
          ctx.drawImage(img, 0, 0);
          URL.revokeObjectURL(url);
        };
        img.src = url;
      } else if (typeof event.data === "string") {
        try {
          const msg = JSON.parse(event.data);
          console.warn("[WS] Server error:", msg);
        } catch (_) {}
      }
    });
  }, [setOnMessage]);

  const startCamera = useCallback(async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { width: { ideal: 640 }, facingMode: "user" },
        audio: false,
      });
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        await videoRef.current.play();
        setCameraActive(true);
        setError(null);
      }
    } catch (err) {
      setError("Camera access denied. Please allow camera permissions in your browser.");
      console.error("[Camera]", err);
    }
  }, []);

  const stopCamera = useCallback(() => {
    clearInterval(captureIntervalRef.current);
    if (videoRef.current?.srcObject) {
      videoRef.current.srcObject.getTracks().forEach((t) => t.stop());
      videoRef.current.srcObject = null;
    }
    setCameraActive(false);
  }, []);

  useEffect(() => {
    if (cameraActive && status === "connected") {
      captureIntervalRef.current = setInterval(() => {
        const video = videoRef.current;
        const canvas = canvasRef.current;
        if (!video || !canvas || video.readyState < 2) return;
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        const ctx = canvas.getContext("2d");
        ctx.drawImage(video, 0, 0);
        canvas.toBlob((blob) => { if (blob) sendFrame(blob); }, "image/jpeg", 0.85);
      }, CAPTURE_INTERVAL_MS);
    } else {
      clearInterval(captureIntervalRef.current);
    }
    return () => clearInterval(captureIntervalRef.current);
  }, [cameraActive, status, sendFrame]);

  const handleStart = async () => {
    await startCamera();
    connect();
  };

  const handleStop = () => {
    stopCamera();
    disconnect();
  };

  const statusColor = { connected: "#22c55e", disconnected: "#ef4444", error: "#f97316" };

  return (
    <div style={styles.container}>
      <h2 style={styles.title}>📹 Live Face Detection Stream</h2>

      <div style={styles.statusBar}>
        <span style={{ ...styles.dot, backgroundColor: statusColor[status] || "#9ca3af" }} />
        <span style={styles.statusText}>WebSocket: <strong>{status}</strong></span>
      </div>

      {error && <div style={styles.error}>{error}</div>}

      <video ref={videoRef} style={{ display: "none" }} muted playsInline />
      <canvas ref={canvasRef} style={{ display: "none" }} />

      <canvas
        ref={displayCanvasRef}
        style={styles.displayCanvas}
      />

      <div style={styles.controls}>
        <button onClick={handleStart} disabled={cameraActive} style={styles.btnStart}>
          ▶ Start Stream
        </button>
        <button onClick={handleStop} disabled={!cameraActive} style={styles.btnStop}>
          ■ Stop Stream
        </button>
      </div>

      <p style={styles.hint}>
        {!cameraActive
          ? "Click ▶ Start Stream to begin. Allow camera access when prompted."
          : status === "connected"
          ? "🟢 Streaming live — your face will be detected in real-time."
          : "⏳ Connecting to server..."}
      </p>
    </div>
  );
}

const styles = {
  container: {
    display: "flex", flexDirection: "column", alignItems: "center",
    gap: "16px", padding: "28px", backgroundColor: "#111827",
    borderRadius: "16px", color: "#f9fafb", maxWidth: "700px", margin: "0 auto",
    boxShadow: "0 4px 24px rgba(0,0,0,0.4)",
  },
  title: { margin: 0, fontSize: "1.35rem", fontWeight: 700 },
  statusBar: { display: "flex", alignItems: "center", gap: "8px" },
  dot: { width: 12, height: 12, borderRadius: "50%", display: "inline-block", transition: "background 0.3s" },
  statusText: { fontSize: "0.9rem", color: "#d1d5db" },
  error: {
    padding: "10px 16px", backgroundColor: "#7f1d1d", borderRadius: "8px",
    fontSize: "0.875rem", color: "#fecaca", width: "100%", textAlign: "center",
  },
  displayCanvas: {
    width: "100%", maxWidth: "640px", borderRadius: "10px",
    border: "2px solid #374151", backgroundColor: "#000000", minHeight: "360px",
  },
  controls: { display: "flex", gap: "14px" },
  btnStart: {
    padding: "11px 28px", backgroundColor: "#16a34a", color: "#fff",
    border: "none", borderRadius: "8px", cursor: "pointer",
    fontWeight: 600, fontSize: "0.95rem", transition: "opacity 0.2s",
  },
  btnStop: {
    padding: "11px 28px", backgroundColor: "#b91c1c", color: "#fff",
    border: "none", borderRadius: "8px", cursor: "pointer",
    fontWeight: 600, fontSize: "0.95rem", transition: "opacity 0.2s",
  },
  hint: { color: "#6b7280", fontSize: "0.8rem", textAlign: "center" },
};
