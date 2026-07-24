from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import traceback

from agents.router import route_message
from database.chat_db import (
    get_all_chats,
    get_dashboard_stats
)

from auth.auth import signup, login

app = FastAPI(title="Multi-Agent AI Customer Support")

# React frontend ko allow karne ke liye
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------
# Request Models
# -------------------------

class ChatRequest(BaseModel):
    message: str


class SignupRequest(BaseModel):
    username: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


# -------------------------
# Health Check
# -------------------------

@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Multi-Agent AI Backend is Ready 🚀"
    }


# -------------------------
# Chat API
# -------------------------

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        reply = route_message(request.message)
        return {"reply": reply}

    except Exception as e:
        print("\n========== CHAT ERROR ==========")
        traceback.print_exc()
        print("================================\n")

        return {"reply": str(e)}


# -------------------------
# History API
# -------------------------

@app.get("/history")
def history():
    return {
        "history": get_all_chats()
    }


# -------------------------
# Dashboard API
# -------------------------

@app.get("/dashboard")
def dashboard():
    return get_dashboard_stats()


# -------------------------
# Signup API
# -------------------------

@app.post("/signup")
def signup_api(request: SignupRequest):
    try:
        return signup(
            request.username,
            request.email,
            request.password
        )

    except Exception as e:
        print("\n========== SIGNUP ERROR ==========")
        traceback.print_exc()
        print("==================================\n")

        return {
            "success": False,
            "message": str(e)
        }


# -------------------------
# Login API
# -------------------------

@app.post("/login")
def login_api(request: LoginRequest):
    try:
        return login(
            request.email,
            request.password
        )

    except Exception as e:
        print("\n========== LOGIN ERROR ==========")
        traceback.print_exc()
        print("=================================\n")

        return {
            "success": False,
            "message": str(e)
        }