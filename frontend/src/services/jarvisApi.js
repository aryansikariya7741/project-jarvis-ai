import { API_ENDPOINTS, getApiUrl } from "../config/apiConfig";

export const sendMessageToJarvis = async (message) => {
  try {
    const response = await fetch(getApiUrl(API_ENDPOINTS.CHAT), {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message }),
    });

    if (!response.ok) {
      throw new Error("Backend request failed");
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error("A.S.T.R.A API Error:", error);

    return {
      success: false,
      reply:
        "Unable to connect to A.S.T.R.A backend. Please check if the backend server is running.",
      error: error.message,
    };
  }
};