# from fastapi import FastAPI # type: ignore
# import asyncio  
# from app.db.statute_lookup import search_statutes
# from app.langGraph_logic.run_graph import run_workflow

# app = FastAPI()

# @app.get("/search/")
# def search(query: str):
#     results = search_statutes(query)
#     return {"query": query, "results": results}

# @app.get("/lawgpt/")
# async def lawgpt(query: str):
#     result = await run_workflow(query)  # ✅ Add `await`
#     return {"query": query, "response": result}



# from fastapi import FastAPI
# from pydantic import BaseModel
# from typing import List, Dict
# from app.db.statute_lookup import search_statutes
# from app.langGraph_logic.run_graph import run_workflow

# app = FastAPI()

# # Define the input structure
# class LawGptInput(BaseModel):
#     query: str
#     history: List[Dict[str, str]] = []

# @app.get("/search/")
# def search(query: str):
#     results = search_statutes(query)
#     return {"query": query, "results": results}

# @app.post("/lawgpt/")
# async def lawgpt(data: LawGptInput):
#     response, updated_history = await run_workflow(data.query, data.history)
#     return {
#         "query": data.query,
#         "response": response,
#         "updated_history": updated_history
#     }








# from fastapi import FastAPI  # type: ignore
# from app.db.statute_lookup import search_statutes
# from app.langGraph_logic.run_graph import run_workflow

# app = FastAPI()

# # 🔍 Basic statute search (from your MongoDB)
# @app.get("/search/")
# def search(query: str):
#     results = search_statutes(query)
#     return {"query": query, "results": results}

# # 🧠 LawGPT logic: Petition Drafting or Legal Chat (handled via LangGraph and MCP)
# @app.get("/lawgpt/")
# async def lawgpt(query: str):
#     result = await run_workflow(query)  # This should call GPT + MCP internally
#     return {"query": query, "response": result}



# from fastapi import FastAPI  # type: ignore
# from app.db.statute_lookup import search_statutes
# from app.langGraph_logic.run_graph import run_workflow  
# app = FastAPI()

# # 🔍 Basic statute search (from your MongoDB)
# @app.get("/search/")
# def search(query: str):
#     results = search_statutes(query)
#     return {"query": query, "results": results}

# # 🧠 LawGPT logic: Petition Drafting or Legal Chat (handled via LangGraph and MCP)
# @app.get("/lawgpt/")
# async def lawgpt(query: str):
#     result = await run_workflow(query)  # ✅ This triggers LangGraph logic correctly
#     return {"query": query, "response": result}


                                                #WORKING FINE WITHOUT MEMORY

# from fastapi import FastAPI
# from fastapi.responses import PlainTextResponse, HTMLResponse
# import markdown2
# from app.db.statute_lookup import search_statutes
# from app.langGraph_logic.run_graph import run_workflow  
# import re 


# app = FastAPI()


# # 🔍 Basic statute search (from your MongoDB)
# @app.get("/search/")
# def search(query: str):
#     results = search_statutes(query)
#     return {"query": query, "results": results}

# # 🧠 LawGPT logic: Petition Drafting or Legal Chat (standard JSON response)
# @app.get("/lawgpt/")
# async def lawgpt(query: str):
#     result = await run_workflow(query)
#     return {"query": query, "response": result}

# @app.get("/lawgpt/pretty/", response_class=HTMLResponse)
# async def lawgpt_pretty(query: str):
#     result = await run_workflow(query)

#     # Convert markdown-style text to HTML
#     html_result = markdown2.markdown(result)

#     return html_result



# from dotenv import load_dotenv
# load_dotenv()

# from fastapi import FastAPI, Depends, HTTPException
# from fastapi.responses import HTMLResponse
# from fastapi.middleware.cors import CORSMiddleware
# from typing import Optional
# import markdown2

# from app.memory.user_auth import router as auth_router
# from app.memory.memory_routes import router as memory_router
# from app.db.statute_lookup import search_statutes
# from app.langGraph_logic.run_graph import run_workflow
# from app.memory.fake_sessions import fake_session_store

# # -----------------------------
# # Simple Session-Based Auth
# # -----------------------------
# def get_current_user():
#     email = fake_session_store.get("current_user")
#     if not email:
#         raise HTTPException(status_code=401, detail="User not logged in")
#     return email

# # -----------------------------
# # FastAPI App Setup
# # -----------------------------
# app = FastAPI()

# # CORS for frontend or Streamlit UI
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Include auth and memory routes
# app.include_router(auth_router)  # /register, /login, /logout
# app.include_router(memory_router, prefix="/memory", tags=["Chat Memory"])

# # -----------------------------
# # Protected Routes
# # -----------------------------

# # 🔍 Statute search
# @app.get("/search/")
# def search(query: str, user_email: str = Depends(get_current_user)):
#     results = search_statutes(query)
#     return {"query": query, "results": results}

# # 🧠 LawGPT JSON response
# @app.get("/lawgpt/")
# async def lawgpt(query: str, chat_id: Optional[str] = None, user_email: str = Depends(get_current_user)):
#     result = await run_workflow(query)
#     return {"query": query, "response": result}

# # 🧠 LawGPT pretty HTML response
# @app.get("/lawgpt/pretty/", response_class=HTMLResponse)
# async def lawgpt_pretty(query: str, user_email: str = Depends(get_current_user)):
#     result = await run_workflow(query)
#     html_result = markdown2.markdown(result)
#     return html_result

# from pydantic import BaseModel

# # 🔧 For frontend POST compatibility
# class ChatRequest(BaseModel):
#     query: str
#     user_id: Optional[str] = None
#     chat_id: Optional[str] = None

# @app.post("/lawgpt/chat")
# async def lawgpt_chat(data: ChatRequest):
#     response = await run_workflow(
#         user_input=data.query,
#         user_id=data.user_id,
#         chat_id=data.chat_id
#     )
#     return {"response": response}

                                              #WORKING FINE THE BELOW ONE IS FOR TESTING PERPOSE ONLY
# from fastapi import FastAPI, Depends, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import HTMLResponse
# from pydantic import BaseModel
# from typing import Optional

# import markdown2
# from dotenv import load_dotenv
# import os

# # Load environment variables
# load_dotenv()

# # -----------------------------
# # Internal Imports
# # -----------------------------
# from app.memory.user_auth import router as auth_router
# from app.memory.memory_routes import router as memory_router
# from app.db.statute_lookup import search_statutes
# from app.langGraph_logic.run_graph import run_workflow  # <-- this is now sync
# from app.memory.fake_sessions import fake_session_store

# # -----------------------------
# # Session-based simple auth
# # -----------------------------
# def get_current_user():
#     email = fake_session_store.get("current_user")
#     if not email:
#         raise HTTPException(status_code=401, detail="User not logged in")
#     return email

# # -----------------------------
# # Initialize FastAPI App
# # -----------------------------
# app = FastAPI(
#     title="LawGPT API",
#     description="A FastAPI-based legal assistant with chat memory and petition drafting capabilities.",
#     version="1.0.0",
# )

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # In production, set specific origin
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # -----------------------------
# # Routers: Auth and Memory
# # -----------------------------
# app.include_router(auth_router)
# app.include_router(memory_router, prefix="/memory", tags=["Chat Memory"])

# # -----------------------------
# # Route: Statute Search
# # -----------------------------
# @app.get("/search/")
# def search(query: str, user_email: str = Depends(get_current_user)):
#     """
#     🔍 Search for legal statutes based on a keyword query.
#     """
#     results = search_statutes(query)
#     return {"query": query, "results": results}

# # -----------------------------
# # Route: LawGPT (JSON API)
# # -----------------------------
# @app.get("/lawgpt/")
# def lawgpt(query: str, chat_id: Optional[str] = None, user_email: str = Depends(get_current_user)):
#     """
#     🧠 Run the LawGPT workflow and return a plain JSON response.
#     """
#     result = run_workflow(user_input=query, user_id=user_email, chat_id=chat_id)
#     return {"query": query, "response": result}

# # -----------------------------
# # Route: LawGPT (Pretty HTML)
# # -----------------------------
# @app.get("/lawgpt/pretty/", response_class=HTMLResponse)
# def lawgpt_pretty(query: str, user_email: str = Depends(get_current_user)):
#     """
#     🧠 Run the LawGPT workflow and return a Markdown-rendered HTML response.
#     """
#     result = run_workflow(user_input=query, user_id=user_email)
#     html_result = markdown2.markdown(result)
#     return html_result

# # -----------------------------
# # Route: LawGPT Chat (POST API)
# # -----------------------------
# class ChatRequest(BaseModel):
#     query: str
#     user_id: str                   # required now (no OAuth2)
#     chat_id: Optional[str] = None

# @app.post("/lawgpt/chat")
# def lawgpt_chat(data: ChatRequest):
#     """
#     📩 POST endpoint for frontend integration.
#     Handles both new and ongoing chat conversations.
#     """
#     response = run_workflow(
#         user_input=data.query,
#         user_id=data.user_id,
#         chat_id=data.chat_id,
#     )
#     return {"response": response}



from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Optional
import markdown2
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# -----------------------------
# Internal Imports
# -----------------------------
from app.memory.user_auth import router as auth_router
from app.memory.memory_routes import router as memory_router
from app.db.statute_lookup import search_statutes
from app.langGraph_logic.run_graph import run_workflow
from app.memory.fake_sessions import fake_session_store

# -----------------------------
# Session-based Simple Auth
# -----------------------------
def get_current_user():
    email = fake_session_store.get("current_user")
    if not email:
        raise HTTPException(status_code=401, detail="User not logged in")
    return email

# -----------------------------
# Initialize FastAPI App
# -----------------------------
app = FastAPI(
    title="LawGPT API",
    description="A FastAPI-based legal assistant with chat memory and petition drafting capabilities.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, set specific origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Routers: Auth and Memory
# -----------------------------
app.include_router(auth_router)
app.include_router(memory_router, prefix="/memory", tags=["Chat Memory"])

# -----------------------------
# Route: Statute Search
# -----------------------------
@app.get("/search/")
def search(query: str, user_email: str = Depends(get_current_user)):
    """
    🔍 Search for legal statutes based on a keyword query.
    """
    results = search_statutes(query)
    return {"query": query, "results": results}

# -----------------------------
# Route: LawGPT (JSON API)
# -----------------------------
@app.get("/lawgpt/")
def lawgpt(query: str, chat_id: Optional[str] = None, user_email: str = Depends(get_current_user)):
    """
    🧠 Run the LawGPT workflow and return a plain JSON response.
    """
    result = run_workflow(user_input=query, user_id=user_email, chat_id=chat_id)
    return {"query": query, "response": result}

# -----------------------------
# Route: LawGPT (Pretty HTML)
# -----------------------------
@app.get("/lawgpt/pretty/", response_class=HTMLResponse)
def lawgpt_pretty(query: str, user_email: str = Depends(get_current_user)):
    """
    🧠 Run the LawGPT workflow and return a Markdown-rendered HTML response.
    """
    result = run_workflow(user_input=query, user_id=user_email)
    html_result = markdown2.markdown(result)
    return html_result

# -----------------------------
# Route: LawGPT Chat (POST API)
# -----------------------------
class ChatRequest(BaseModel):
    query: str
    user_id: str                   # required now (no OAuth2)
    chat_id: Optional[str] = None

@app.post("/lawgpt/chat")
def lawgpt_chat(data: ChatRequest):
    """
    📩 POST endpoint for frontend integration.
    Handles both new and ongoing chat conversations.
    """
    response = run_workflow(
        user_input=data.query,
        user_id=data.user_id,
        chat_id=data.chat_id,
    )
    return {"response": response}
