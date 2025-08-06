# app/memory/memory_routes.py

from fastapi import APIRouter, Depends, HTTPException
from fastapi import Request
from jose import jwt, JWTError
from pydantic import BaseModel
from typing import Optional

from app.memory import chat_memory
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

# --- Auth setup ---


SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")



def get_current_user(request: Request):
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    token = auth_header.split(" ")[1]  # Extract token after "Bearer"

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid token payload")
        return email
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

# --- Pydantic Models ---

class ChatCreate(BaseModel):
    title: Optional[str] = None


class MessageAdd(BaseModel):
    chat_id: str
    sender: str  # "user" or "gpt"
    message: str

class RenameChat(BaseModel):
    chat_id: str
    new_title: str


# --- Routes ---

@router.post("/chat/create")
def create_chat(data: ChatCreate, user_email: str = Depends(get_current_user)):
    chat_id = chat_memory.create_chat_session(user_email, data.title)
    return {"chat_id": chat_id}

@router.get("/chat/list")
def list_chats(user_email: str = Depends(get_current_user)):
    return chat_memory.list_user_chats(user_email)

@router.get("/chat/history/{chat_id}")
def get_history(chat_id: str, user_email: str = Depends(get_current_user)):
    # Optional: you can add check if the chat_id belongs to the user
    return chat_memory.get_chat_history(chat_id)

@router.post("/chat/message")
def add_message(data: MessageAdd, user_email: str = Depends(get_current_user)):
    chat_memory.add_message(data.chat_id, data.sender, data.message)
    return {"status": "message added"}

@router.post("/chat/rename")
def rename_chat(data: RenameChat, user_email: str = Depends(get_current_user)):
    chat_memory.rename_chat(data.chat_id, data.new_title)
    return {"status": "chat renamed"}
