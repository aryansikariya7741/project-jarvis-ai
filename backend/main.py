from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from agents.intent_agent import detect_intent_and_plan
from agents.action_router import route_action
from safety.safety_checker import check_action_safety
from safety.pending_actions import (
    create_pending_action,
    approve_pending_action,
    cancel_pending_action,
    remove_pending_action
)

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


class ActionDecisionRequest(BaseModel):
    action_id: str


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
            "safety": {
                "safe": True,
                "requires_confirmation": False,
                "risk_level": "none"
            },
            "pending_action": None,
            "source": "backend"
        }

    intent_result = detect_intent_and_plan(user_message)
    safety_result = check_action_safety(user_message, intent_result)

    if safety_result.get("requires_confirmation"):
        pending_action = create_pending_action(
            user_message=user_message,
            intent_result=intent_result,
            safety_result=safety_result
        )

        return {
            "success": True,
            "user_message": user_message,
            "reply": (
                "This action may be risky and needs your confirmation before I continue."
            ),
            "intent": intent_result.get("intent", "unknown"),
            "action_required": intent_result.get("action_required", False),
            "action_plan": intent_result.get("action_plan", []),
            "required_tool": intent_result.get("required_tool", "none"),
            "confidence": intent_result.get("confidence", 0.0),
            "routed": False,
            "route": "safety_checker",
            "execution_status": "awaiting_confirmation",
            "execution_result": {
                "module": "safety_checker",
                "executed": False,
                "status": "awaiting_confirmation",
                "message": safety_result.get("reason"),
                "matched_keywords": safety_result.get("matched_keywords", [])
            },
            "safety": safety_result,
            "pending_action": {
                "action_id": pending_action.get("action_id"),
                "status": pending_action.get("status"),
                "expires_at": pending_action.get("expires_at")
            },
            "source": "safety-layer"
        }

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
        "safety": safety_result,
        "pending_action": None,
        "source": "action-router"
    }


@app.post("/actions/approve")
def approve_action(request: ActionDecisionRequest):
    pending_action = approve_pending_action(request.action_id)

    if not pending_action:
        return {
            "success": False,
            "reply": "Pending action not found or expired.",
            "execution_status": "expired_or_missing",
            "execution_result": {}
        }

    user_message = pending_action.get("user_message")
    intent_result = pending_action.get("intent_result")

    routing_result = route_action(
        user_message=user_message,
        intent_result=intent_result,
        approved=True
    )

    remove_pending_action(request.action_id)

    return {
        "success": True,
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
        "safety": pending_action.get("safety_result"),
        "pending_action": None,
        "source": "approved-action-router"
    }


@app.post("/actions/cancel")
def cancel_action(request: ActionDecisionRequest):
    pending_action = cancel_pending_action(request.action_id)

    if not pending_action:
        return {
            "success": False,
            "reply": "Pending action not found or already expired.",
            "execution_status": "expired_or_missing",
            "execution_result": {}
        }

    return {
        "success": True,
        "reply": "Action cancelled. I did not execute the risky task.",
        "intent": pending_action.get("intent_result", {}).get("intent", "unknown"),
        "action_required": pending_action.get("intent_result", {}).get("action_required", False),
        "action_plan": pending_action.get("intent_result", {}).get("action_plan", []),
        "required_tool": pending_action.get("intent_result", {}).get("required_tool", "none"),
        "confidence": pending_action.get("intent_result", {}).get("confidence", 0.0),
        "routed": False,
        "route": "safety_checker",
        "execution_status": "cancelled",
        "execution_result": {
            "module": "safety_checker",
            "executed": False,
            "status": "cancelled",
            "message": "User cancelled the risky action."
        },
        "safety": pending_action.get("safety_result"),
        "pending_action": None,
        "source": "safety-layer"
    }