# 🎯 Real-Time Face Detection Video Streaming System

A production-ready full-stack system that streams live video from a React
frontend, detects faces in real-time using MediaPipe, draws bounding boxes
with Pillow, stores ROI data in PostgreSQL, and returns annotated frames —
all over WebSockets.

---

## ⚡ Quick Start (Under 5 Minutes)

### Prerequisites
- Docker Desktop (running)
- Git
- A webcam

### 1 — Clone or Extract the Project

If you received this as a folder, just open a terminal inside it.

    cd face-detection-system

### 2 — Copy Environment File

    cp .env.example .env

No changes needed for local development. All defaults work out of the box.

### 3 — Build and Run Everything

    docker-compose up --build

First run takes ~3–5 minutes to download images and install dependencies.
Subsequent runs start in under 30 seconds.

### 4 — Open the App

    http://localhost:3000

Click **▶ Start Stream**, allow camera access, and face detection begins.

### 5 — View API Docs

    http://localhost:8000/docs

---

## 🌐 Endpoints

| Method    | URL                        | Description                          |
|-----------|----------------------------|--------------------------------------|
| WebSocket | ws://localhost:8000/api/v1/stream | Send frames, receive annotated frames |
| GET       | /api/v1/roi                | Get stored bounding box records      |
| GET       | /health                    | System health check                  |

### WebSocket Protocol

- **Send:** Raw JPEG/PNG frame bytes (binary)
- **Receive:** Annotated JPEG bytes with green bounding box drawn
- **Error Response:** JSON `{"error": "frame_too_large", "detail": "..."}`

### GET /api/v1/roi

    GET /api/v1/roi?limit=50&offset=0

    Response:
    {
      "total": 142,
      "limit": 50,
      "offset": 0,
      "records": [
        {
          "id": 1,
          "frame_id": "3f2a1b...",
          "x": 210,
          "y": 95,
          "width": 180,
          "height": 220,
          "confidence": 0.97,
          "timestamp": "2026-05-01T14:32:10.123Z"
        }
      ]
    }

---

## 🏗️ Architecture

    Browser (React)
        │
        │  WebSocket (binary JPEG frames)
        ▼
    FastAPI Backend
        ├── API Layer        → routes/stream.py, routes/roi.py
        ├── Service Layer    → StreamService, ROIService
        ├── Processing Layer → FaceDetector (MediaPipe), ROIExtractor, FrameAnnotator (Pillow)
        ├── Streaming Layer  → ConnectionManager (WebSocket lifecycle)
        └── Repository Layer → ROIRepository (SQLAlchemy async)
                                    │
                                    ▼
                              PostgreSQL
                              roi_records table

---

## 📁 Project Structure

    face-detection-system/
    ├── backend/
    │   ├── app/
    │   │   ├── api/          ← Routes (WebSocket + REST)
    │   │   ├── services/     ← Business logic
    │   │   ├── processing/   ← MediaPipe + Pillow
    │   │   ├── streaming/    ← WebSocket manager
    │   │   ├── repositories/ ← DB queries
    │   │   ├── models/       ← ORM + Pydantic
    │   │   └── core/         ← Config, exceptions, logging
    │   └── tests/            ← Unit + integration tests
    ├── frontend/
    │   └── src/
    │       ├── components/   ← VideoStream, ROIDataTable
    │       ├── hooks/        ← useWebSocket, useROIData
    │       └── services/     ← Axios API client
    ├── docker-compose.yml
    └── .env

---

## 🧪 Running Tests

    # Run all tests
    docker-compose exec backend pytest tests/ -v

    # With coverage
    docker-compose exec backend pytest tests/ -v --cov=app --cov-report=term-missing

---

## 🗄️ Database

Connect to PostgreSQL directly:

    docker-compose exec db psql -U faceuser -d face_detection

    -- View latest detections
    SELECT * FROM roi_records ORDER BY timestamp DESC LIMIT 10;

    -- Count total detections
    SELECT COUNT(*) FROM roi_records;

---

## 🔐 Security Settings (.env)

| Variable              | Default | Description                     |
|-----------------------|---------|---------------------------------|
| MAX_FRAME_SIZE_BYTES  | 5242880 | Max frame size (5 MB)           |
| RATE_LIMIT_PER_MINUTE | 60      | API requests per IP per minute  |
| WS_MAX_CONNECTIONS    | 10      | Max concurrent WebSocket clients|

---

## 🛑 Stopping

    docker-compose down          # Stop, keep database
    docker-compose down -v       # Stop, delete all data

## 🔄 Rebuild After Code Changes

    docker-compose up --build

---

## 🐛 Troubleshooting

| Problem                     | Solution                                           |
|-----------------------------|----------------------------------------------------|
| Camera not working          | Allow permissions in browser → Site Settings       |
| Backend won't start         | Check DB is healthy: docker-compose logs db        |
| Port already in use         | Change ports in docker-compose.yml                 |
| Face not detected           | Improve lighting, move closer, face camera directly|
| WebSocket keeps reconnecting| Check backend logs: docker-compose logs backend    |

---

## 📦 Tech Stack

| Layer          | Technology             |
|----------------|------------------------|
| Frontend       | React 18, WebSocket API|
| Backend        | Python 3.11, FastAPI   |
| Face Detection | MediaPipe 0.10         |
| Image Drawing  | Pillow (PIL)           |
| Database       | PostgreSQL 16          |
| ORM            | SQLAlchemy 2.0 (async) |
| Containers     | Docker, Docker Compose |

---

## 🤖 AI Assistance Disclosure

This project was designed and implemented with AI assistance (Claude by Anthropic).
AI accelerated architecture design, boilerplate generation, and documentation.
All logic was reviewed for correctness, particularly the MediaPipe coordinate
conversion, async SQLAlchemy session management, and WebSocket binary frame handling.

---

MIT License
