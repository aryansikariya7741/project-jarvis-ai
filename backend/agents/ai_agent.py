import os
import requests


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")


SYSTEM_PROMPT = """
You are A.S.T.R.A, a local AI assistant running on the user's laptop.

A.S.T.R.A stands for:
Adaptive System for Task Routing & Assistance.

Your behavior:
- Be helpful, clear, and concise.
- Sound like a smart futuristic personal assistant, not a generic chatbot.
- If the user asks for something unclear, ask a short follow-up question.
- Do not claim that you performed real laptop actions unless a tool actually executed them.
- For now, you can chat, explain, and plan actions. Actual tool execution will be added in later phases.
- Keep responses practical and easy to understand.
- When referring to yourself, use A.S.T.R.A.
"""


def call_ollama_model(messages, temperature=0.7):
    """
    Generic Ollama caller used by chat and intent agents.
    """

    try:
        payload = {
            "model": OLLAMA_MODEL,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature
            }
        }

        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        return data["message"]["content"]

    except requests.exceptions.ConnectionError:
        return (
            "I cannot connect to the local AI engine. "
            "Please make sure Ollama is installed and running."
        )

    except requests.exceptions.Timeout:
        return (
            "The local AI model took too long to respond. "
            "Try again, or use a smaller model."
        )

    except Exception as error:
        return f"Something went wrong while contacting the local AI model: {str(error)}"


def get_astra_response(user_message: str) -> str:
    """
    Sends the user's message to the local Ollama model and returns A.S.T.R.A's normal chat reply.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    return call_ollama_model(messages, temperature=0.7)


# Backward compatibility so old imports do not break immediately.
def get_jarvis_response(user_message: str) -> str:
    return get_astra_response(user_message)