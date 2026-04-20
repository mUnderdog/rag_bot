from utils import chat_history, get_rag_response
from schemas import ChatInput
from fastapi import FastAPI

app = FastAPI()

@app.post("/rag-chat")
def rag_chat(data: ChatInput):
    reply = get_rag_response(data.message)
    return {"response": reply}

@app.post("/reset")
def reset_chat():
    global chat_history
    chat_history = []
    return {"message": "chat reset"}