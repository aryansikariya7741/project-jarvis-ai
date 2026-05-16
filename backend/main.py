from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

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
    user_message = request.message

    return {
        "success": True,
        "user_message": user_message,
        "reply": f"Command received: {user_message}. Backend connection is working successfully.",
        "source": "backend"
    }