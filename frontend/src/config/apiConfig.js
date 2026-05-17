const API_BASE_URL = import.meta.env.VITE_BACKEND_BASE_URL;

export const API_ENDPOINTS = {
  CHAT: "/chat",
  HEALTH: "/health",
  APPROVE_ACTION: "/actions/approve",
  CANCEL_ACTION: "/actions/cancel",
};

export const getApiUrl = (endpoint) => {
  return `${API_BASE_URL}${endpoint}`;
};