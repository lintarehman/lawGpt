# import os
# from openai import AzureOpenAI  # type: ignore
# from dotenv import load_dotenv

# load_dotenv()

# client = AzureOpenAI(
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
#     api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
# )

# # 🧠 Conversation history memory (in-memory for now)
# conversation_memory = {}  # { session_id: [messages] }

# # ✅ For MCP-based structured response (petition or chat)
# def generate_gpt_response(mcp_decision: dict, session_id: str = "default") -> str:
#     if session_id not in conversation_memory:
#         conversation_memory[session_id] = [{"role": "system", "content": "You are a helpful legal assistant."}]

#     history = conversation_memory[session_id]

#     if mcp_decision.get("mode") == "legal_chat":
#         history.append({"role": "user", "content": mcp_decision["query"]})

#     elif mcp_decision.get("next_action") == "generate_petition":
#         prompt = f"Draft a legal petition for a {mcp_decision['petition_type']} case with the following details:\n"
#         for key, value in mcp_decision["provided_info"].items():
#             prompt += f"{key.replace('_', ' ').title()}: {value}\n"
#         history.append({"role": "user", "content": prompt})

#     elif mcp_decision.get("next_action") == "ask_for_more_info":
#         missing = ", ".join(mcp_decision["missing_fields"])
#         prompt = f"To proceed with drafting the petition, please provide the following missing info: {missing}"
#         history.append({"role": "user", "content": prompt})

#     else:
#         history.append({"role": "user", "content": "Please clarify your legal query."})

#     # GPT Response
#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#         messages=history
#     )
#     reply = response.choices[0].message.content
#     history.append({"role": "assistant", "content": reply})

#     return reply


# # ✅ For raw classification or custom tasks like classifier.py
# def generate_response_from_messages(messages: list[dict]) -> str:
#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#         messages=messages
#     )
#     return response.choices[0].message.content


# # 💬 Ask GPT to request missing petition fields
# def ask_missing_fields(missing_fields: list) -> str:
#     prompt = f"The user is missing the following required fields for a petition: {', '.join(missing_fields)}. Ask the user for these details."
#     messages = [
#         {"role": "system", "content": "You are a helpful legal assistant."},
#         {"role": "user", "content": prompt}
#     ]

#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#         messages=messages
#     )
#     return response.choices[0].message.content


                                                #WORKING ALREADY WITHOUT MEMORY

# import os
# import json
# from dotenv import load_dotenv
# from openai import AzureOpenAI
# from app.langGraph_logic.petition_schema import petition_templates
# from app.langGraph_logic.petition_formats import dynamic_petition_template  # ✅ NEW

# load_dotenv()

# # 🧠 Azure GPT setup
# client = AzureOpenAI(
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
#     api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
# )

# # 🧠 Memory per session
# conversation_memory = {}

# # ✅ Main GPT responder for LangGraph/MCP
# def generate_gpt_response(mcp_decision: dict | str, session_id: str = "default") -> str:
#     if session_id not in conversation_memory:
#         conversation_memory[session_id] = [{"role": "system", "content": "You are a helpful legal assistant."}]

#     history = conversation_memory[session_id]

#     if isinstance(mcp_decision, str):
#         mcp_decision = {
#             "mode": "legal_chat",
#             "query": mcp_decision
#         }

#     if mcp_decision.get("mode") == "legal_chat":
#         history.append({"role": "user", "content": mcp_decision.get("query", "Please clarify your legal query.")})

#     elif mcp_decision.get("next_action") == "generate_petition":
#         petition_type = mcp_decision.get("petition_type", "general")
#         provided = mcp_decision.get("provided_info", {})

#         # 🔧 Fill format safely with defaults
#         formatted_petition = dynamic_petition_template.format(
#             location=provided.get("location", "________"),
#             petitioner_line=provided.get("complainant_name", provided.get("petitioner_name", "________")),
#             respondent_line=provided.get("accused_name", provided.get("respondent_name", "________")),
#             petition_type_upper=petition_type.upper(),
#             petition_type_lower=petition_type.lower(),
#             party_intro=provided.get("party_intro", "________"),
#             facts=provided.get("incident_description", provided.get("facts", "________")),
#         )

#         history.append({"role": "user", "content": f"Please polish and finalize the following petition:\n\n{formatted_petition}"})

#     elif mcp_decision.get("next_action") == "ask_for_more_info":
#         missing = ", ".join(mcp_decision.get("missing_fields", []))
#         prompt = f"To draft the petition, please provide the following missing information: {missing}"
#         history.append({"role": "user", "content": prompt})

#     else:
#         history.append({"role": "user", "content": "Please clarify your legal query."})

#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#         messages=history
#     )
#     reply = response.choices[0].message.content.strip()
#     history.append({"role": "assistant", "content": reply})

#     print("\n🧠 GPT Response:\n", reply)
#     return reply

# # ✅ Raw GPT usage (used for field extraction and internal logic)
# def generate_response_from_messages(messages: list[dict]) -> str:
#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#         messages=messages
#     )
#     reply = response.choices[0].message.content.strip()
#     print("\n🧠 GPT Raw Response:\n", reply)
#     return reply

# # ✅ Ask GPT to request missing fields from user
# def ask_missing_fields(missing_fields: list) -> str:
#     prompt = f"The user is missing the following required fields for a petition: {', '.join(missing_fields)}. Ask the user for these details."
#     messages = [
#         {"role": "system", "content": "You are a helpful legal assistant."},
#         {"role": "user", "content": prompt}
#     ]
#     return generate_response_from_messages(messages)

# # ✅ Extract petition fields using schema and GPT
# async def extract_petition_fields(text: str, petition_type: str = "harassment") -> dict:
#     schema = petition_templates.get(petition_type, {}).get("required_fields", [])
#     prompt = f"""
# Extract the following fields from the given user text: {', '.join(schema)}.
# Return the output as a valid JSON dictionary. Any missing value should have an empty string.

# User Text: \"\"\"{text}\"\"\"
# """

#     messages = [
#         {"role": "system", "content": "You extract legal petition fields in JSON format."},
#         {"role": "user", "content": prompt}
#     ]

#     raw = generate_response_from_messages(messages)

#     # 🔹 Handle optional code block formatting like ```json
#     if raw.startswith("```"):
#         raw = raw.strip("`").strip()
#         if raw.startswith("json"):
#             raw = raw[4:].strip()

#     try:
#         extracted = json.loads(raw)
#         print("\n✅ Extracted Fields:\n", extracted)
#         return extracted if isinstance(extracted, dict) else {}
#     except Exception as e:
#         print("❌ JSON Parse Error:\n", e)
#         print("🧠 Raw Response:\n", raw)
#         return {}



                                              
                                              
                                              
                                              #MEMORY F



# import os
# import json
# from dotenv import load_dotenv
# from openai import AzureOpenAI

# from app.langGraph_logic.petition_schema import petition_templates
# from app.langGraph_logic.petition_formats import dynamic_petition_template
# from app.memory.chat_memory import get_chat_history, add_message

# load_dotenv()

# client = AzureOpenAI(
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
#     api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
# )

# # ----------------------
# # Main GPT Response Logic
# # ----------------------

# def generate_gpt_response(mcp_decision: dict | str, user_id: str = None, chat_id: str = None) -> str:
#     if isinstance(mcp_decision, str):
#         mcp_decision = {
#             "mode": "legal_chat",
#             "query": mcp_decision
#         }

#     # --- Legal Chat ---
#     if mcp_decision.get("mode") == "legal_chat":
#         messages = [{"role": "system", "content": "You are a helpful legal assistant."}]

#         if user_id and chat_id:
#             from app.memory.chat_memory import get_chat_history
#             history = get_chat_history(user_id, chat_id)
#             messages += history

#         user_msg = {"role": "user", "content": mcp_decision.get("query", "Please clarify your legal query.")}
#         messages.append(user_msg)

#         response = client.chat.completions.create(
#             model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#             messages=messages
#         )
#         return response.choices[0].message.content.strip()

#     # --- Petition Generation ---
#     elif mcp_decision.get("next_action") == "generate_petition":
#         petition_type = mcp_decision.get("petition_type", "general")
#         provided = mcp_decision.get("provided_info", {})

#         formatted = dynamic_petition_template.format(
#             location=provided.get("location", "________"),
#             petitioner_line=provided.get("complainant_name", provided.get("petitioner_name", "________")),
#             respondent_line=provided.get("accused_name", provided.get("respondent_name", "________")),
#             petition_type_upper=petition_type.upper(),
#             petition_type_lower=petition_type.lower(),
#             party_intro=provided.get("party_intro", "________"),
#             facts=provided.get("incident_description", provided.get("facts", "________")),
#         )

#         prompt = f"Please polish and finalize the following petition:\n\n{formatted}"
#         messages = [
#             {"role": "system", "content": "You are a helpful legal assistant."},
#             {"role": "user", "content": prompt}
#         ]

#         response = client.chat.completions.create(
#             model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#             messages=messages
#         )
#         return response.choices[0].message.content.strip()

#     # --- Missing Fields ---
#     elif mcp_decision.get("next_action") == "ask_for_more_info":
#         missing = ", ".join(mcp_decision.get("missing_fields", []))
#         prompt = f"To draft the petition, please provide the following missing information: {missing}"

#         messages = [
#             {"role": "system", "content": "You are a helpful legal assistant."},
#             {"role": "user", "content": prompt}
#         ]
#         response = client.chat.completions.create(
#             model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#             messages=messages
#         )
#         return response.choices[0].message.content.strip()

#     # --- Fallback ---
#     messages = [
#         {"role": "system", "content": "You are a helpful legal assistant."},
#         {"role": "user", "content": "Please clarify your legal query."}
#     ]
#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#         messages=messages
#     )
#     return response.choices[0].message.content.strip()

# # ----------------------
# # Field Extraction
# # ----------------------

# def extract_petition_fields(text: str, petition_type: str = "harassment") -> dict:
#     schema = petition_templates.get(petition_type, {}).get("required_fields", [])
#     prompt = f"""
# Extract the following fields from the user text: {', '.join(schema)}.
# Return as valid JSON. Leave missing values empty.

# User Text: \"\"\"{text}\"\"\"
# """
#     messages = [
#         {"role": "system", "content": "You extract legal petition fields in JSON."},
#         {"role": "user", "content": prompt}
#     ]
#     raw = generate_response_from_messages(messages)

#     # Handle code block wrapping
#     if raw.startswith("```"):
#         raw = raw.strip("`").strip()
#         if raw.startswith("json"):
#             raw = raw[4:].strip()

#     try:
#         return json.loads(raw) if isinstance(raw, str) else {}
#     except Exception as e:
#         print("❌ JSON error:", e)
#         return {}

# def generate_response_from_messages(messages: list[dict]) -> str:
#     response = client.chat.completions.create(
#         model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#         messages=messages
#     )
#     return response.choices[0].message.content.strip()

# def ask_missing_fields(missing_fields: list) -> str:
#     prompt = f"The user is missing the following required fields: {', '.join(missing_fields)}. Ask the user for these details."
#     return generate_response_from_messages([
#         {"role": "system", "content": "You are a helpful legal assistant."},
#         {"role": "user", "content": prompt}
#     ])


                                                            #PETITION FIX 

import os
import json
from dotenv import load_dotenv
from openai import AzureOpenAI

from app.langGraph_logic.petition_schema import petition_templates
from app.langGraph_logic.petition_formats import dynamic_petition_template
from app.memory.chat_memory import get_chat_history, add_message

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

# ----------------------
# Main GPT Response Logic
# ----------------------

def generate_gpt_response(mcp_decision: dict | str, user_id: str = None, chat_id: str = None) -> str:
    print("🧪 [Debug] MCP Decision received in GPT response:", mcp_decision)

    if isinstance(mcp_decision, str):
        mcp_decision = {
            "mode": "legal_chat",
            "query": mcp_decision
        }

    next_action = mcp_decision.get("next_action")
    print("✅ [Debug] Next Action:", next_action)

    # --- Legal Chat ---
    if mcp_decision.get("mode") == "legal_chat":
        messages = [{"role": "system", "content": "You are a helpful legal assistant."}]

        if user_id and chat_id:
            history = get_chat_history(user_id, chat_id)
            messages += history

        user_msg = {"role": "user", "content": mcp_decision.get("query", "Please clarify your legal query.")}
        messages.append(user_msg)

        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=messages
        )
        return response.choices[0].message.content.strip()

    # --- Petition Generation ---
    elif next_action == "generate_petition":
        petition_type = mcp_decision.get("petition_type", "general").strip().lower()
        provided = mcp_decision.get("provided_info", {})

        formatted = dynamic_petition_template.format(
            location=provided.get("location", "________"),
            petitioner_line=provided.get("complainant_name", provided.get("petitioner_name", "________")),
            respondent_line=provided.get("accused_name", provided.get("respondent_name", "________")),
            petition_type_upper=petition_type.upper(),
            petition_type_lower=petition_type.lower(),
            party_intro=provided.get("party_intro", "________"),
            facts=provided.get("incident_description", provided.get("facts", "________")),
        )

        prompt = f"Please polish and finalize the following petition:\n\n{formatted}"
        messages = [
            {"role": "system", "content": "You are a helpful legal assistant."},
            {"role": "user", "content": prompt}
        ]

        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=messages
        )
        return response.choices[0].message.content.strip()

    # --- Missing Fields ---
    elif next_action == "ask_for_more_info":
        missing = ", ".join(mcp_decision.get("missing_fields", []))
        prompt = f"To draft the petition, please provide the following missing information: {missing}"

        messages = [
            {"role": "system", "content": "You are a helpful legal assistant."},
            {"role": "user", "content": prompt}
        ]
        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=messages
        )
        return response.choices[0].message.content.strip()

    # --- Fallback ---
    print("⚠️ Reached fallback in GPT response. No valid action matched.")
    messages = [
        {"role": "system", "content": "You are a helpful legal assistant."},
        {"role": "user", "content": "Please clarify your legal query."}
    ]
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=messages
    )
    return response.choices[0].message.content.strip()

# ----------------------
# Field Extraction
# ----------------------

def extract_petition_fields(text: str, petition_type: str = "harassment") -> dict:
    schema = petition_templates.get(petition_type.strip().lower(), {}).get("required_fields", [])
    prompt = f"""
Extract the following fields from the user text: {', '.join(schema)}.
Return as valid JSON. Leave missing values empty.

User Text: \"\"\"{text}\"\"\"
"""
    messages = [
        {"role": "system", "content": "You extract legal petition fields in JSON."},
        {"role": "user", "content": prompt}
    ]
    raw = generate_response_from_messages(messages)

    # Handle code block wrapping
    if raw.startswith:
        raw = raw.strip("`").strip()
        if raw.startswith("json"):
            raw = raw[4:].strip()

    try:
        parsed = json.loads(raw) if isinstance(raw, str) else {}
        return {k: parsed.get(k, "") for k in schema}
    except Exception as e:
        print("❌ JSON error:", e)
        return {}

def generate_response_from_messages(messages: list[dict]) -> str:
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=messages
    )
    return response.choices[0].message.content.strip()

def ask_missing_fields(missing_fields: list) -> str:
    prompt = f"The user is missing the following required fields: {', '.join(missing_fields)}. Ask the user for these details."
    return generate_response_from_messages([
        {"role": "system", "content": "You are a helpful legal assistant."},
        {"role": "user", "content": prompt}
    ])