"""
FastAPI AI Chat Application
Concepts covered: App setup, CORS middleware, static files, router inclusion
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routes import chat, health
from app.config import settings

# --- App Initialization ---
app = FastAPI(
    title="AI Chat API",
    description="Learn FastAPI by building an LLM-powered chat app",
    version="1.0.0",
)

# --- Middleware (CORS) ---
# Allows our frontend (served separately or same origin) to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Include Routers ---
app.include_router(health.router, tags=["Health"])
app.include_router(chat.router, prefix="/api", tags=["Chat"])

# --- Static Files (serves our HTML/JS frontend) ---
app.mount("/", StaticFiles(directory="static", html=True), name="static")
