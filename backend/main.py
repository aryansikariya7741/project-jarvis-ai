from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from agents.intent_agent import detect_intent_and_plan
from agents.action_router import route_action

load_dotenv()

app = FastAPI(
    title="A.S.T.R.A AI Backend",
    description="Backend server for Adaptive System for Task Routing & Assistance",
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
        "message": "A.S.T.R.A AI Backend is running successfully",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "A.S.T.R.A AI Backend"
    }


@app.post("/chat")
def chat_with_astra(request: ChatRequest):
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
            "routed": False,
            "route": "none",
            "execution_status": "not_started",
            "execution_result": {},
            "source": "backend"
        }

    intent_result = detect_intent_and_plan(user_message)
    routing_result = route_action(user_message, intent_result)

    return {
        "success": True,
        "user_message": user_message,
        "reply": routing_result.get("reply"),
        "intent": intent_result.get("intent", "unknown"),
        "action_required": intent_result.get("action_required", False),
        "action_plan": intent_result.get("action_plan", []),
        "required_tool": intent_result.get("required_tool", "none"),
        "confidence": intent_result.get("confidence", 0.0),
        "routed": routing_result.get("routed", False),
        "route": routing_result.get("route", "unsupported"),
        "execution_status": routing_result.get("status", "unknown"),
        "execution_result": routing_result.get("execution_result", {}),
        "source": "action-router"
    }