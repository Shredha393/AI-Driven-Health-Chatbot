from fastapi import APIRouter
from backend.app.models.chat_model import ChatRequest
from backend.app.services.chat_service import get_chat_response

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest):
    response = get_chat_response(request.message)

    return {
        "response": response
    }