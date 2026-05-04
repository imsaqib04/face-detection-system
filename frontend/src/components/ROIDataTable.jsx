import React from "react";
import { useROIData } from "../hooks/useROIData";

export default function ROIDataTable() {
  const { roiRecords, loading, error, refetch } = useROIData(5000);

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <h3 style={styles.title}>📊 ROI Detection History</h3>
        <button onClick={refetch} style={styles.refreshBtn} disabled={loading}>
          {loading ? "⏳ Loading..." : "↻ Refresh"}
        </button>
      </div>

      {error && <div style={styles.error}>⚠️ {error}</div>}

      <div style={styles.tableWrapper}>
        <table style={styles.table}>
          <thead>
            <tr>
              {["ID", "Frame ID", "X", "Y", "Width", "Height", "Confidence", "Time"].map((h) => (
                <th key={h} style={styles.th}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {roiRecords.length === 0 ? (
              <tr>
                <td colSpan={8} style={{ ...styles.td, textAlign: "center", color: "#6b7280", padding: "24px" }}>
                  No detections recorded yet. Start the stream to begin.
                </td>
              </tr>
            ) : (
              roiRecords.map((r) => (
                <tr key={r.id} style={styles.row}>
                  <td style={styles.td}>{r.id}</td>
                  <td style={{ ...styles.td, fontFamily: "monospace", fontSize: "0.72rem", color: "#9ca3af" }}>
                    {r.frame_id.slice(0, 8)}…
                  </td>
                  <td style={styles.td}>{r.x}</td>
                  <td style={styles.td}>{r.y}</td>
                  <td style={styles.td}>{r.width}</td>
                  <td style={styles.td}>{r.height}</td>
                  <td style={{ ...styles.td, color: r.confidence > 0.85 ? "#4ade80" : "#facc15" }}>
                    {(r.confidence * 100).toFixed(1)}%
                  </td>
                  <td style={{ ...styles.td, fontSize: "0.75rem", color: "#9ca3af" }}>
                    {new Date(r.timestamp).toLocaleTimeString()}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
      <p style={styles.footer}>Auto-refreshes every 5 seconds · Showing last 20 records</p>
    </div>
  );
}

const styles = {
  container: {
    backgroundColor: "#1f2937", borderRadius: "16px", padding: "22px",
    color: "#f9fafb", maxWidth: "900px", margin: "0 auto",
    boxShadow: "0 4px 24px rgba(0,0,0,0.4)",
  },
  header: { display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "16px" },
  title: { margin: 0, fontSize: "1.1rem", fontWeight: 600 },
  refreshBtn: {
    padding: "6px 14px", backgroundColor: "#374151", color: "#d1d5db",
    border: "1px solid #4b5563", borderRadius: "6px", cursor: "pointer", fontSize: "0.85rem",
  },
  error: { color: "#fca5a5", marginBottom: "12px", fontSize: "0.875rem" },
  tableWrapper: { overflowX: "auto" },
  table: { width: "100%", borderCollapse: "collapse" },
  th: {
    padding: "10px 14px", textAlign: "left", backgroundColor: "#374151",
    fontSize: "0.78rem", fontWeight: 600, color: "#9ca3af",
    borderBottom: "1px solid #4b5563", whiteSpace: "nowrap",
  },
  td: { padding: "9px 14px", fontSize: "0.85rem", borderBottom: "1px solid #374151" },
  row: {},
  footer: { marginTop: "12px", color: "#4b5563", fontSize: "0.75rem", textAlign: "right" },
};
