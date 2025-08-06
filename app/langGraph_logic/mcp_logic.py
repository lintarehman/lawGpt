

# from .petition_schema import petition_templates # type: ignore

# def analyze_petition_intent(user_input: str, extracted_info: dict, petition_type: str):
#     """
#     Given the extracted information from user input, check what's missing
#     for a specific petition type.
#     """
#     required_fields = petition_templates.get(petition_type, {}).get("required_fields", [])
#     missing_fields = []

#     for field in required_fields:
#         if field not in extracted_info or not extracted_info[field]:
#             missing_fields.append(field)

#     if not missing_fields:
#         return {
#             "status": "ready_to_draft",
#             "next_action": "generate_petition",
#             "missing_fields": [],
#             "provided_info": extracted_info
#         }

#     return {
#         "status": "incomplete",
#         "next_action": "ask_for_more_info",
#         "missing_fields": missing_fields,
#         "provided_info": extracted_info
#     }

# def mcp_decision(user_input: str, mode: str, extracted_info: dict = {}, petition_type: str = ""):
#     """
#     Main MCP logic entrypoint.
#     - For legal_chat: just respond.
#     - For petition_drafting: check required fields and return next step.
#     """
#     if mode == "legal_chat":
#         return {
#             "mode": "legal_chat",
#             "action": "answer_query",
#             "query": user_input
#         }

#     elif mode == "petition_drafting":
#         return analyze_petition_intent(user_input, extracted_info, petition_type)

#     else:
#         return {"error": "Unknown mode"}



# app/langgraph_logic/mcp_logic.py


# from ..gpt_logic.gpt_response import extract_petition_fields  
# from .petition_schema import petition_templates  # Petition templates
# from app.memory.chat_memory import get_chat_history

# def analyze_petition_intent(extracted_info: dict, petition_type: str):
#     """
#     Given extracted info, determine if the petition is ready to draft
#     or more info is needed.
#     """
#     required_fields = petition_templates.get(petition_type, {}).get("required_fields", [])
#     missing_fields = []

#     for field in required_fields:
#         if field not in extracted_info or not extracted_info[field]:
#             missing_fields.append(field)

#     if not missing_fields:
#         return {
#             "status": "ready_to_draft",
#             "next_action": "generate_petition",
#             "missing_fields": [],
#             "provided_info": extracted_info
#         }

#     return {
#         "status": "incomplete",
#         "next_action": "ask_for_more_info",
#         "missing_fields": missing_fields,
#         "provided_info": extracted_info
#     }

# # ✅ FIX: Accepts extra keyword args like 'extracted_info' without crashing
# async def mcp_decision(user_input: str, mode: str = "default", petition_type: str = "", extracted_info: dict = None):
#     """
#     Main MCP logic entrypoint.
#     Automatically extracts petition fields if mode is petition_drafting.
#     """
#     if mode == "legal_chat":
#         return {
#             "mode": "legal_chat",
#             "action": "answer_query",
#             "query": user_input
#         }

#     elif mode == "petition_drafting":
#         # 🧠 Step 1: Use GPT to extract fields from input
#         if not extracted_info:
#             extracted_info = await extract_petition_fields(user_input, petition_type)

#         # ✅ Step 2: Analyze completeness
#         return analyze_petition_intent(extracted_info, petition_type)

#     else:
#         return {"error": "Unknown mode"}






                                              #MEMROY FUCKED UP (but its working)

# from typing import List, Dict, Optional

# from ..gpt_logic.gpt_response import extract_petition_fields
# from .petition_schema import petition_templates
# from app.memory.chat_memory import get_history, add_message


# # def merge_extracted_fields(history_responses: List[Dict]) -> dict:
# #     merged = {}
# #     for item in history_responses:
# #         if item.get("role", "").lower() == "system" and "extracted_fields" in item:
# #             merged.update(item["extracted_fields"])
# #     return merged

# def merge_extracted_fields(history_responses: List[Dict]) -> dict:
#     merged = {}
#     print("\n🧠 Merging extracted fields from memory:")
#     for item in history_responses:
#         if item.get("role", "").lower() == "system" and "extracted_fields" in item:
#             print("📄 Found extracted:", item["extracted_fields"])
#             merged.update(item["extracted_fields"])
#     print("✅ Final merged dict:", merged)
#     return merged



# def analyze_petition_intent(extracted_info: dict, petition_type: str) -> Dict:
#     required_fields = petition_templates.get(petition_type, {}).get("required_fields", [])
#     missing_fields = [
#         field for field in required_fields
#         if field not in extracted_info or not extracted_info[field]
#     ]

#     if not missing_fields:
#         return {
#             "status": "ready_to_draft",
#             "next_action": "generate_petition",
#             "missing_fields": [],
#             "provided_info": extracted_info
#         }

#     return {
#         "status": "incomplete",
#         "next_action": "ask_for_more_info",
#         "missing_fields": missing_fields,
#         "provided_info": extracted_info
#         }




# def mcp_decision(
#     user_input: str,
#     mode: str = "default",
#     petition_type: str = "",
#     extracted_info: Optional[dict] = None,
#     user_id: Optional[str] = None,
#     chat_id: Optional[str] = None
# ) -> Dict:
#     if mode == "legal_chat":
#         return {
#             "mode": "legal_chat",
#             "action": "answer_query",
#             "query": user_input
#         }

#     elif mode == "petition_drafting":
#         full_prompt = user_input
#         merged_info = {}

#         if user_id and chat_id:
#             history = get_history(user_id, chat_id)

#             # 🧠 Merge previously extracted fields
#             merged_info = merge_extracted_fields(history)

#             # 🧠 Include last 10 messages (user + assistant) for better GPT context
#             formatted_history = []
#             for msg in history[-10:]:  
#                 role = msg.get("role", "user")
#                 speaker = "User" if role == "user" else "Assistant"
#                 content = msg.get("content", "")
#                 formatted_history.append(f"{speaker}: {content}")

#             # ➕ Append current user message
#             formatted_history.append(f"User: {user_input}")
#             full_prompt = "\n".join(formatted_history)

#         # 🤖 Extract any new fields from GPT
#         new_extracted = extract_petition_fields(full_prompt, petition_type)

#         if new_extracted:
#             merged_info.update(new_extracted)

#             # 💾 Save new extracted fields to memory
#             add_message(
#                 user_id=user_id,
#                 chat_id=chat_id,
#                 role="system",
#                 content="Extracted fields for petition.",
#                 extracted_fields=new_extracted
#             )

#         # 🔍 Decide what’s next
#         return analyze_petition_intent(merged_info, petition_type)

#     else:
#         return {"error": "Unknown mode"}





                                              #TESTInG PETITION ISSUe

from typing import List, Dict, Optional

from ..gpt_logic.gpt_response import extract_petition_fields
from .petition_schema import petition_templates
from app.memory.chat_memory import get_history, add_message


# def merge_extracted_fields(history_responses: List[Dict]) -> dict:
#     merged = {}
#     for item in history_responses:
#         if item.get("role", "").lower() == "system" and "extracted_fields" in item:
#             merged.update(item["extracted_fields"])
#     return merged

def merge_extracted_fields(history_responses: List[Dict]) -> dict:
    merged = {}
    print("\n🧠 Merging extracted fields from memory:")
    for item in history_responses:
        if item.get("role", "").lower() == "system" and "extracted_fields" in item:
            print("📄 Found extracted:", item["extracted_fields"])
            for key, value in item["extracted_fields"].items():
                if value:  # Only merge non-empty values
                    merged[key] = value
    print("✅ Final merged dict:", merged)
    return merged



def analyze_petition_intent(extracted_info: dict, petition_type: str) -> Dict:
    required_fields = petition_templates.get(petition_type, {}).get("required_fields", [])
    missing_fields = [
        field for field in required_fields
        if field not in extracted_info or not extracted_info[field]
    ]

    if not missing_fields:
        return {
            "status": "ready_to_draft",
            "next_action": "generate_petition",
            "missing_fields": [],
            "provided_info": extracted_info
        }

    return {
        "status": "incomplete",
        "next_action": "ask_for_more_info",
        "missing_fields": missing_fields,
        "provided_info": extracted_info
        }




def mcp_decision(
    user_input: str,
    mode: Optional[str] = None,
    petition_type: str = "",
    extracted_info: Optional[dict] = None,
    user_id: Optional[str] = None,
    chat_id: Optional[str] = None
) -> Dict:
    mode = mode or "legal_chat"
    print("\n📥 [MCP] New user input received:", user_input)
    print("🧭 Mode:", mode)
    print("📂 Petition Type:", petition_type)
    print("👤 User ID:", user_id)
    print("💬 Chat ID:", chat_id)

    if mode == "legal_chat":
        print("💡 Detected mode: Legal Chat")
        return {
            "mode": "legal_chat",
            "action": "answer_query",
            "query": user_input
        }

    elif mode == "petition_drafting":
        print("🧾 Detected mode: Petition Drafting")
        full_prompt = user_input
        merged_info = {}

        if user_id and chat_id:
            print("🔍 Retrieving chat history...")
            history = get_history(user_id, chat_id)
            print(f"🗂️ Retrieved {len(history)} messages from memory")

            # 🧠 Merge previously extracted fields
            merged_info = merge_extracted_fields(history)

            # 🧠 Prepare last 10 messages for GPT context
            formatted_history = []
            for msg in history[-10:]:  
                role = msg.get("role", "user")
                speaker = "User" if role == "user" else "Assistant"
                content = msg.get("content", "")
                formatted_history.append(f"{speaker}: {content}")

            # ➕ Append current user message
            formatted_history.append(f"User: {user_input}")
            full_prompt = "\n".join(formatted_history)

        print("📤 Full prompt for GPT extraction:\n", full_prompt)

        # 🤖 Extract new fields using GPT
        new_extracted = extract_petition_fields(full_prompt, petition_type)
        print("🆕 New fields extracted:", new_extracted)

        if new_extracted:
            for key, value in new_extracted.items():
                if value:  # Only overwrite if value is non-empty
                    merged_info[key] = value

            # 💾 Save new extracted fields to memory
            print("💾 Saving extracted fields to memory...")
            add_message(
                user_id=user_id,
                chat_id=chat_id,
                role="system",
                content="Extracted fields for petition.",
                extracted_fields=new_extracted
            )

        # 🔍 Analyze for missing or complete fields
        result = analyze_petition_intent(merged_info, petition_type)
        result["petition_type"] = petition_type  # ✅ Add this line

        print("🧾 Petition Status:", result["status"])
        print("❓ Missing Fields:", result["missing_fields"])
        return result

    else:
        print("❌ Unknown mode provided to MCP")
        return {"error": "Unknown mode"}
