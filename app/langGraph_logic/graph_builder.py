
# from langgraph.graph import StateGraph, END
# from typing import TypedDict, Literal, List
# from app.langGraph_logic.classifier import classify_query
# from app.langGraph_logic.mcp_logic import mcp_decision
# from app.gpt_logic.gpt_response import generate_gpt_response, ask_missing_fields


# class GraphState(TypedDict, total=False):
#     user_input: str
#     mode: Literal["legal_chat", "petition_drafting"]
#     extracted_info: dict
#     petition_type: str
#     status: Literal["ready_to_draft", "incomplete"]
#     next_action: str
#     missing_fields: List[str]
#     provided_info: dict
#     query: str
#     response: str

# # Define the structure of the data passed between nodes
# def entrypoint(state):
#     user_input = state["user_input"]
#     mode = classify_query(user_input)  # chat or petition
#     state["mode"] = mode
#     return state


# def mcp_node(state):
#     user_input = state["user_input"]
#     mode = state["mode"]
#     extracted_info = state.get("extracted_info", {})
#     petition_type = state.get("petition_type", "harassment")  # default for demo

#     decision = mcp_decision(user_input, mode, extracted_info, petition_type)
#     state.update(decision)
#     return state


# def gpt_node(state):
#     mode = state["mode"]

#     if mode == "legal_chat":
#         state["response"] = generate_gpt_response(state["query"])

#     elif mode == "petition_drafting":
#         if state["status"] == "ready_to_draft":
#             state["response"] = generate_gpt_response(
#                 f"Draft a {state.get('petition_type')} petition with this info: {state.get('provided_info')}"
#             )
#         elif state["status"] == "incomplete":
#             missing = state.get("missing_fields", [])
#             state["response"] = ask_missing_fields(missing)

#     return state



# def build_graph():
#     builder = StateGraph(GraphState)
#     builder.add_node("start", entrypoint)
#     builder.add_node("mcp", mcp_node)
#     builder.add_node("gpt", gpt_node)

#     builder.set_entry_point("start")
#     builder.add_edge("start", "mcp")
#     builder.add_edge("mcp", "gpt")
#     builder.add_edge("gpt", END)

#     return builder.compile()



# # from langgraph.graph import MessageGraph
# # from app.langGraph_logic.classifier import classify_query
# # from app.langGraph_logic.mcp_logic import mcp_decision
# # from app.gpt_logic.gpt_response import generate_gpt_response

# # # ✅ Node 1: Entry point
# # def entrypoint(state):
# #     messages = state["messages"]
# #     last_user_message = messages[-1]["content"] if messages else ""
# #     return {"messages": messages, "user_input": last_user_message}

# # # ✅ Node 2: Classification node
# # def classify_node(state):
# #     query = state["user_input"]
# #     intent, category = classify_query(query)
# #     state["intent"] = intent
# #     state["category"] = category
# #     return state

# # # ✅ Node 3: MCP logic node
# # def mcp_node(state):
# #     return mcp_decision(state)

# # # ✅ Node 4: GPT generation node
# # def gpt_response_node(state):
# #     messages = state["messages"]
# #     response = generate_gpt_response(messages)
# #     state["response"] = response
# #     return state

# # # ✅ Graph builder
# # def build_graph():
# #     graph = MessageGraph()

# #     graph.add_node("entrypoint", entrypoint)
# #     graph.add_node("classify", classify_node)
# #     graph.add_node("mcp", mcp_node)
# #     graph.add_node("gpt", gpt_response_node)

# #     graph.set_entry_point("entrypoint")
# #     graph.add_edge("entrypoint", "classify")
# #     graph.add_edge("classify", "mcp")
# #     graph.add_edge("mcp", "gpt")
# #     graph.set_finish_point("gpt")

# #     return graph
