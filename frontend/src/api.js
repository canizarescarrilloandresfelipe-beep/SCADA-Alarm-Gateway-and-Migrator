import axios from "axios";

const API_URL = process.env.REACT_APP_API_URL || "http://127.0.0.1:8000";

export const getAlarms = (filters) => {
  return axios.get(`${API_URL}/alarms`, { params: filters });
};

export const getTopTags = (limit = 5) => {
  return axios.get(`${API_URL}/alarms/top-tags?limit=${limit}`);
};
