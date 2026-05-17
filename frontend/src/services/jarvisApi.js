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

export const approvePendingAction = async (actionId) => {
  try {
    const response = await fetch(getApiUrl(API_ENDPOINTS.APPROVE_ACTION), {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ action_id: actionId }),
    });

    if (!response.ok) {
      throw new Error("Approve request failed");
    }

    return await response.json();
  } catch (error) {
    console.error("A.S.T.R.A Approve Error:", error);

    return {
      success: false,
      reply: "Unable to approve the pending action.",
      error: error.message,
    };
  }
};

export const cancelPendingAction = async (actionId) => {
  try {
    const response = await fetch(getApiUrl(API_ENDPOINTS.CANCEL_ACTION), {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ action_id: actionId }),
    });

    if (!response.ok) {
      throw new Error("Cancel request failed");
    }

    return await response.json();
  } catch (error) {
    console.error("A.S.T.R.A Cancel Error:", error);

    return {
      success: false,
      reply: "Unable to cancel the pending action.",
      error: error.message,
    };
  }
};