# test_chat_memory.py

from app.memory.chat_memory import create_chat_session

# Simulated user ID for testing
user_id = "test_user_123"

# Create a new chat session
chat_id = create_chat_session(user_id, title="Divorce Petition Test")

print(f"✅ New chat ID: {chat_id}")
