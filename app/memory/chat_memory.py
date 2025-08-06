
# from datetime import datetime
# from bson import ObjectId
# from pymongo import MongoClient
# import os

# # --- MongoDB setup ---
# MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
# client = MongoClient(MONGO_URI)
# db = client["lawgpt_db"]

# chat_sessions = db["chat_sessions"]
# chat_messages = db["chat_messages"]

# # --- Create a new chat session ---
# def create_chat_session(user_id: str, title: str = "Untitled Chat") -> str:
#     chat = {
#         "user_id": user_id,
#         "title": title,
#         "created_at": datetime.utcnow()
#     }
#     result = chat_sessions.insert_one(chat)
#     return str(result.inserted_id)

# # --- List all chat sessions for a user ---
# def list_user_chats(user_id: str):
#     chats = chat_sessions.find({"user_id": user_id}).sort("created_at", -1)
#     return [
#         {
#             "chat_id": str(chat["_id"]),
#             "title": chat["title"],
#             "created_at": chat["created_at"]
#         }
#         for chat in chats
#     ]

# # --- Get message history for a chat session ---
# def get_chat_history(chat_id: str):
#     messages = chat_messages.find({"chat_id": ObjectId(chat_id)}).sort("timestamp", 1)
#     return [
#         {
#             "sender": msg["sender"],
#             "message": msg["message"],
#             "timestamp": msg["timestamp"]
#         }
#         for msg in messages
#     ]

# # --- Add a new message to chat history ---
# def add_message(chat_id: str, sender: str, message: str):
#     entry = {
#         "chat_id": ObjectId(chat_id),
#         "sender": sender,  # "user" or "gpt"
#         "message": message,
#         "timestamp": datetime.utcnow()
#     }
#     chat_messages.insert_one(entry)




#                                                              #IDKKK

# from typing import List, Dict, Optional
# from pymongo import MongoClient
# from datetime import datetime
# import os
# from uuid import uuid4
# from dotenv import load_dotenv

# load_dotenv()

# # Connect to MongoDB
# MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
# client = MongoClient(MONGO_URI)
# db = client["lawgpt"]
# memory_collection = db["chat_memory"]

# # ✅ Create a new chat session (stores metadata like title and timestamp)
# def create_chat_session(user_id: str, title: str = "New Chat") -> str:
#     chat_id = str(uuid4())

#     chat_session = {
#         "chat_id": chat_id,
#         "user_id": user_id,
#         "title": title,
#         "messages": [],
#         "created_at": datetime.utcnow(),
#         "updated_at": datetime.utcnow()
#     }

#     print("📦 Inserting chat into MongoDB...")
#     result = memory_collection.insert_one(chat_session)
#     print("✅ Chat session inserted with ID:", result.inserted_id)

#     return chat_id

# # ✅ Add a message to chat history (user or assistant, optional extracted_fields)
# def add_message(
#     user_id: str,
#     chat_id: str,
#     role: str,
#     content: str,
#     extracted_fields: Optional[Dict] = None
# ):
#     message = {
#         "user_id": user_id,
#         "chat_id": chat_id,
#         "role": role,
#         "content": content,
#         "timestamp": datetime.utcnow()
#     }

#     if extracted_fields:
#         message["extracted_fields"] = extracted_fields

#     memory_collection.insert_one(message)

# # ✅ Get all raw messages in a chat (used by get_chat_history)
# def get_history(user_id: str, chat_id: str) -> List[Dict]:
#     cursor = memory_collection.find({
#         "user_id": user_id,
#         "chat_id": chat_id,
#         "role": {"$in": ["user", "assistant", "gpt"]}  # avoid metadata docs
#     }).sort("timestamp", 1)
#     return list(cursor)

# # ✅ Get simplified chat history for GPT prompt building
# def get_chat_history(user_id: str, chat_id: str) -> List[Dict[str, str]]:
#     history = get_history(user_id, chat_id)
#     return [{"role": msg["role"], "content": msg["content"]} for msg in history]

# # ✅ List all chat sessions with title and created_at
# def list_user_chats(user_id: str) -> List[Dict]:
#     chats = list(memory_collection.find({
#         "user_id": user_id,
#         "role": {"$exists": False}  # ensures we fetch only metadata docs
#     }))

#     return [
#         {
#             "chat_id": chat["chat_id"],
#             "title": chat.get("title", "Untitled Chat"),
#             "created_at": chat.get("created_at")
#         }
#         for chat in chats
#     ]

# # ✅ (Optional) Rename a chat
# def rename_chat(chat_id: str, new_title: str):
#     memory_collection.update_one(
#         {"chat_id": chat_id, "role": {"$exists": False}},
#         {"$set": {"title": new_title}}
#     )


                                                       #DUPLICATION REMOVAL 

from typing import List, Dict, Optional
from pymongo import MongoClient
from datetime import datetime
import os
from uuid import uuid4
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["lawgpt"]

chat_sessions = db["chat_sessions"]
chat_messages = db["chat_messages"]


def create_chat_session(user_id: str, title: str = "New Chat") -> str:
    chat_id = str(uuid4())
    session = {
        "chat_id": chat_id,
        "user_id": user_id,
        "title": title,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    print("📦 Inserting chat session into MongoDB...")
    chat_sessions.insert_one(session)
    print("✅ Chat session created with ID:", chat_id)
    return chat_id


def add_message(
    user_id: str,
    chat_id: str,
    role: str,
    content: str,
    extracted_fields: Optional[Dict] = None
):
    message = {
        "user_id": user_id,
        "chat_id": chat_id,
        "role": role,
        "content": content,
        "timestamp": datetime.utcnow()
    }
    if extracted_fields:
        message["extracted_fields"] = extracted_fields

    chat_messages.insert_one(message)

    chat_sessions.update_one(
        {"chat_id": chat_id, "user_id": user_id},
        {"$set": {"updated_at": datetime.utcnow()}}
    )


def get_history(user_id: str, chat_id: str) -> List[Dict]:
    cursor = chat_messages.find({
        "user_id": user_id,
        "chat_id": chat_id,
        "role": {"$in": ["user", "assistant", "gpt", "system"]}
    }).sort("timestamp", 1)
    return list(cursor)


def get_chat_history(user_id: str, chat_id: str, limit: Optional[int] = None) -> List[Dict[str, str]]:
    cursor = chat_messages.find({
        "user_id": user_id,
        "chat_id": chat_id,
        "role": {"$in": ["user", "assistant", "gpt"]}
    }).sort("timestamp", -1)

    if limit:
        cursor = cursor.limit(limit)

    messages = list(cursor)
    messages.reverse()

    return [{"role": msg["role"], "content": msg["content"]} for msg in messages]


def get_extracted_field_history(user_id: str, chat_id: str) -> List[Dict]:
    cursor = chat_messages.find({
        "user_id": user_id,
        "chat_id": chat_id,
        "extracted_fields": {"$exists": True}
    }).sort("timestamp", 1)

    return list(cursor)


def list_user_chats(user_id: str) -> List[Dict]:
    chats = list(chat_sessions.find({"user_id": user_id}))
    return [
        {
            "chat_id": chat["chat_id"],
            "title": chat.get("title", "Untitled Chat"),
            "created_at": chat.get("created_at")
        }
        for chat in chats
    ]


def rename_chat(chat_id: str, new_title: str):
    chat_sessions.update_one(
        {"chat_id": chat_id},
        {"$set": {"title": new_title}}
    )
