from fastapi import APIRouter

from models.chat_request import (
    ChatRequest
)

from services.rag_service import (
    RagService
)

router = APIRouter(
    prefix="/api",
    tags=["Chat"]
)

rag_service = RagService()

@router.post("/chat")

def ask_question(
        request: ChatRequest
):

    response = rag_service.generate_answer(
        request.question
    )

    return response
