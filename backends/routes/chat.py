from fastapi import APIRouter
from models.chat_request import ChatRequest

router = APIRouter()

@router.post("/chat")
def chat(
        request: ChatRequest
):
    return {
        "question": request.question,
        "answer": f"AI response for: {request.question}"
    }
