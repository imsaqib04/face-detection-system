import React from "react";
import VideoStream from "./components/VideoStream";
import ROIDataTable from "./components/ROIDataTable";

export default function App() {
  return (
    <div style={styles.app}>
      <header style={styles.header}>
        <h1 style={styles.headerTitle}>🎯 Real-Time Face Detection System</h1>
        <p style={styles.headerSub}>MediaPipe · FastAPI · WebSocket · PostgreSQL</p>
      </header>
      <main style={styles.main}>
        <VideoStream />
        <div style={{ marginTop: "32px" }}>
          <ROIDataTable />
        </div>
      </main>
    </div>
  );
}

const styles = {
  app: { minHeight: "100vh", backgroundColor: "#030712", fontFamily: "Inter, sans-serif" },
  header: { padding: "24px 32px", borderBottom: "1px solid #1f2937", textAlign: "center" },
  headerTitle: { color: "#f9fafb", fontSize: "1.8rem", margin: 0 },
  headerSub: { color: "#6b7280", marginTop: "6px", fontSize: "0.9rem" },
  main: { padding: "32px 16px" },
};
