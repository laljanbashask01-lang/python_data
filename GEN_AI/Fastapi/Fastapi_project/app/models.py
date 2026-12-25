"""
Concepts covered: Pydantic models, request/response schemas, validation
"""
from pydantic import BaseModel, Field
from typing import Optional


class Message(BaseModel):
    """Single chat message"""
    role: str = Field(..., description="Role: user or assistant")
    content: str = Field(..., min_length=1, description="Message content")


class ChatRequest(BaseModel):
    """Request body for chat endpoint"""
    message: str = Field(..., min_length=1, max_length=4000)
    history: list[Message] = Field(default_factory=list)


class ChatResponse(BaseModel):
    """Response from chat endpoint"""
    reply: str
    model: str
    usage: Optional[dict] = None


class ErrorResponse(BaseModel):
    """Standard error response"""
    detail: str
    status_code: int
