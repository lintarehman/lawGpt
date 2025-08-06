# from app.langGraph_logic.classifier import classify_query
# from app.langGraph_logic.mcp_logic import mcp_decision
# from app.gpt_logic.gpt_response import extract_petition_fields, generate_gpt_response, ask_missing_fields

# async def run_workflow(user_input: str, mode: str = None, petition_type: str = "harassment"):
#     # 🔍 Step 1: Classify query
#     mode = mode or classify_query(user_input)
#     print(f"[Classifier] Mode: {mode}")

#     # 💬 Step 2: If general legal chat
#     if mode == "legal_chat":
#         response = generate_gpt_response(user_input)
#         return response

#     # 📄 Step 3: Petition drafting logic
#     elif mode == "petition_drafting":
#         try:
#             # Extract fields from the user input
#             extracted_info = await extract_petition_fields(user_input, petition_type=petition_type)
#             print(f"[Extractor] Extracted Info: {extracted_info}")

#             # Run MCP logic to decide what's missing
#             mcp_result = await mcp_decision(user_input, mode="petition_drafting", extracted_info=extracted_info, petition_type=petition_type)
#             print(f"[MCP] Decision: {mcp_result}")

#             if mcp_result["status"] == "ready_to_draft":
#                 final_prompt = f"Draft a legal petition for a {petition_type} case using the following details:\n{extracted_info}"
#                 print(f"[Prompt to GPT] {final_prompt}")
#                 return generate_gpt_response(final_prompt)

#             else:
#                 # Ask for missing fields (this can be sync if no GPT involved)
#                 missing = mcp_result.get("missing_fields", [])
#                 follow_up_question = await ask_missing_fields(missing)  # make sure this is also async
#                 return follow_up_question

#         except Exception as e:
#             return f"❌ Error in petition workflow: {str(e)}"

#     # ❓ Unknown classification
#     else:
#         return "Invalid mode detected."

                                                    # part 2


# from app.langGraph_logic.graph_builder import build_graph

# graph = build_graph()
# workflow = graph.compile()

# async def run_workflow(query: str, history: list[dict] = None):
#     if history is None:
#         history = []

#     updated_messages = history + [{"role": "user", "content": query}]
#     result = workflow.invoke({"messages": updated_messages})

#     assistant_reply = result.get("messages", [])[-1]
#     updated_messages.append(assistant_reply)

#     return assistant_reply["content"], updated_messages


                                                    #WORKING WITH MEMORY

# from langgraph.graph import StateGraph, END
# from app.langGraph_logic.classifier import classify_query
# from app.langGraph_logic.mcp_logic import mcp_decision
# from app.gpt_logic.gpt_response import generate_gpt_response

# # ------------------------
# # 🧠 LangGraph Nodes
# # ------------------------

# def classify(state):
#     user_input = state["user_input"]
#     mode = classify_query(user_input)
#     print("🧠 Mode classified as:", mode)
#     return {**state, "mode": mode}

# def run_mcp(state):
#     user_input = state["user_input"]
#     mode = state.get("mode", "legal_chat")
#     petition_type = state.get("petition_type", "harassment")

#     mcp_output = mcp_decision(
#         user_input=user_input,
#         mode=mode,
#         petition_type=petition_type,
#     )
#     print("🧠 MCP Output:", mcp_output)
#     return {**state, "mcp_output": mcp_output}

# def generate_response(state):
#     user_id = state.get("user_id")
#     chat_id = state.get("chat_id")
#     gpt_reply = generate_gpt_response(state["mcp_output"], user_id=user_id, chat_id=chat_id)

#     state["response"] = gpt_reply
#     return state


# # ------------------------
# # 🧠 Graph Definition
# # ------------------------

# workflow = StateGraph(state_schema=dict)

# workflow.add_node("classify", classify)
# workflow.add_node("mcp_logic", run_mcp)
# workflow.add_node("generate_response", generate_response)

# workflow.set_entry_point("classify")
# workflow.add_edge("classify", "mcp_logic")
# workflow.add_edge("mcp_logic", "generate_response")
# workflow.add_edge("generate_response", END)

# app_graph = workflow.compile()

# # ------------------------
# # 🚀 Runner Function (SYNC)
# # ------------------------

# def run_workflow(user_input: str, petition_type: str = "harassment", session_id: str = "default", user_id: str = "anonymous", chat_id: str = "default"):
#     initial_state = {
#         "user_input": user_input,
#         "petition_type": petition_type,
#         "session_id": session_id,
#         "user_id": user_id,
#         "chat_id": chat_id,
#     }

#     final_state = None
#     for step in app_graph.stream(initial_state):
#         print(f"\n🔹 Step: {step}")
#         final_state = step

#     if final_state:
#         state_values = list(final_state.values())[0]
#         return state_values.get("response", "⚠️ No response key in final state.")
    
#     return "⚠️ No final state returned."



                                    #PETITIOOOOONNNNMNNNNNNNNNNN
# run_graph.py
from langgraph.graph import StateGraph, END
from app.langGraph_logic.classifier import classify_user_input
from app.langGraph_logic.mcp_logic import mcp_decision
from app.gpt_logic.gpt_response import generate_gpt_response


# Define the shared state structure
class State(dict):
    user_input: str
    session_id: str
    user_id: str
    chat_id: str
    mode: str = None
    petition_type: str = None
    response: str = None
    mcp_result: dict = None  # ✅ NEW: store mcp result here


# 🧠 Node 1: Classify user input (chat or petition)
def classify(state: State) -> State:
    user_input = state["user_input"]
    result = classify_user_input(user_input)

    print("🧠 Classification Result:", result)

    updated_state = {
        **state,
        "mode": result["mode"],
        "petition_type": result.get("petition_type", None)
    }

    return updated_state


# 🧩 Node 2: Run MCP logic
def run_mcp(state: State) -> State:
    print("⚙️ Running MCP logic...")

    print("🧭 Mode:", state.get("mode"))
    print("📂 Petition Type:", state.get("petition_type"))

    mcp_result = mcp_decision(
        user_input=state["user_input"],
        petition_type=state.get("petition_type", ""),
        user_id=state["user_id"],
        chat_id=state["chat_id"],
        mode=state.get("mode")
    )

    print("📦 MCP Result:", mcp_result)

    return {**state, "mcp_result": mcp_result}  # ✅ Only add mcp_result


# 🤖 Node 3: Final GPT response generation
def generate_response(state: State) -> State:
    print("🧾 Generating GPT response...")

    final_output = generate_gpt_response(
        mcp_decision=state.get("mcp_result", state),  # ✅ Use only mcp_result if present
        user_id=state["user_id"],
        chat_id=state["chat_id"]
    )

    return {**state, "response": final_output}


# 🔁 Conditional router
def router(state: State):
    if state["mode"] == "legal_chat":
        return "generate_response"
    elif state["mode"] == "petition_drafting":
        return "run_mcp"
    else:
        raise ValueError(f"Unknown mode: {state['mode']}")


# 🛠️ Build LangGraph
def build_graph():
    graph = StateGraph(State)

    graph.add_node("classify", classify)
    graph.add_node("run_mcp", run_mcp)
    graph.add_node("generate_response", generate_response)

    graph.set_entry_point("classify")
    graph.add_conditional_edges("classify", router)
    graph.add_edge("run_mcp", "generate_response")
    graph.add_edge("generate_response", END)

    return graph.compile()


# 🚀 Run the workflow
def run_workflow(
    user_input: str,
    session_id: str = "default",
    user_id: str = "anonymous",
    chat_id: str = "default"
) -> str:
    graph = build_graph()

    initial_state = {
        "user_input": user_input,
        "session_id": session_id,
        "user_id": user_id,
        "chat_id": chat_id
    }

    final_state = graph.invoke(initial_state)
    return final_state["response"]
