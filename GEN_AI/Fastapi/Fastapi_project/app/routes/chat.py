"""
Concepts covered: POST route, dependency injection, async HTTP calls,
error handling, request validation
"""
from fastapi import APIRouter, Depends, HTTPException
from app.models import ChatRequest, ChatResponse
from app.services.llm_service import LLMService, get_llm_service

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    llm: LLMService = Depends(get_llm_service),
):
    """
    Send a message to the LLM and get a response.
    Demonstrates: POST, Depends, async, error handling, Pydantic validation
    """
    try:
        result = await llm.get_completion(
            message=request.message,
            history=request.history,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM API error: {str(e)}")
