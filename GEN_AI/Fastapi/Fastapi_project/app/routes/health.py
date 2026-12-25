"""
Concepts covered: Simple GET route, status responses
"""
from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Basic health check endpoint"""
    return {"status": "healthy", "service": "ai-chat-api"}
