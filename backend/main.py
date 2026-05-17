from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from agents.ai_agent import get_jarvis_response
from agents.intent_agent import detect_intent_and_plan

load_dotenv()

app = FastAPI(
    title="Jarvis AI Backend",
    description="Backend server for Jarvis AI Assistant",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Jarvis AI Backend is running successfully",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "Jarvis AI Backend"
    }


@app.post("/chat")
def chat_with_jarvis(request: ChatRequest):
    user_message = request.message.strip()

    if not user_message:
        return {
            "success": False,
            "reply": "Please enter a command or message.",
            "intent": "unknown",
            "action_required": False,
            "action_plan": [],
            "required_tool": "none",
            "confidence": 0.0,
            "source": "backend"
        }

    intent_result = detect_intent_and_plan(user_message)

    intent = intent_result.get("intent", "unknown")
    action_required = intent_result.get("action_required", False)

    if intent == "chat_response" and action_required is False:
        ai_reply = get_jarvis_response(user_message)

        return {
            "success": True,
            "user_message": user_message,
            "reply": ai_reply,
            "intent": intent,
            "action_required": False,
            "action_plan": [],
            "required_tool": "none",
            "confidence": intent_result.get("confidence", 0.0),
            "source": "ollama-local-model"
        }

    return {
        "success": True,
        "user_message": user_message,
        "reply": intent_result.get(
            "reply",
            "I have prepared an action plan for this command."
        ),
        "intent": intent,
        "action_required": action_required,
        "action_plan": intent_result.get("action_plan", []),
        "required_tool": intent_result.get("required_tool", "none"),
        "confidence": intent_result.get("confidence", 0.0),
        "source": "intent-planner"
    }