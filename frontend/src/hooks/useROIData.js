import { useState, useEffect, useCallback } from "react";
import axios from "axios";

const API_URL = process.env.REACT_APP_API_URL || "http://localhost:8000/api/v1";

export function useROIData(autoRefreshInterval = 5000) {
  const [roiRecords, setRoiRecords] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchROI = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const { data } = await axios.get(`${API_URL}/roi`, {
        params: { limit: 20, offset: 0 },
      });
      setRoiRecords(data.records);
    } catch (err) {
      setError(err.message || "Failed to fetch ROI data");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchROI();
    const interval = setInterval(fetchROI, autoRefreshInterval);
    return () => clearInterval(interval);
  }, [fetchROI, autoRefreshInterval]);

  return { roiRecords, loading, error, refetch: fetchROI };
}
