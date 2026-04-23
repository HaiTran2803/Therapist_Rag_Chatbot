from fastapi import APIRouter
from pydantic import BaseModel
from backend.services.rag import retrieve
from backend.services.mistralClient import chat_mistral
from backend.services.memory import get_history, save_message
from backend.services.emotion import detect_emotion

router = APIRouter()
# định nghĩa cấu trúc dữ liệu
class ChatRequest(BaseModel):
    user_id: str
    message: str

@router.post("/chat")
def chat(request: ChatRequest):
    user_id = request.user_id
    message = request.message

    context_data = retrieve(message)
    context = "\n".join([f"User: {q}\nTherapist: {a}" for q, a in context_data])

    emotion = detect_emotion(message)
    history = get_history(user_id)

    messages = [
        #### prompt here
        {"role": "system", "content": f"You are a professional therapist. User emotion: {emotion}"},
        *history,
        {"role": "user", "content": f"Context:\n{context}\n\nUser: {message}"}
    ]

    response = chat_mistral(messages)

    save_message(user_id, "user", message)
    save_message(user_id, "assistant", response)

    return {"response": response, "emotion": emotion}