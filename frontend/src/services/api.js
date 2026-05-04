import axios from "axios";

const API_URL = process.env.REACT_APP_API_URL || "http://localhost:8000/api/v1";

const apiClient = axios.create({
  baseURL: API_URL,
  timeout: 10000,
  headers: { "Content-Type": "application/json" },
});

export const getROIRecords = (limit = 20, offset = 0) =>
  apiClient.get("/roi", { params: { limit, offset } });

export default apiClient;
