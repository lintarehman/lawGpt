# test_mcp.py

from app.langGraph_logic.classifier import classify_user_input # type: ignore
from app.langGraph_logic.mcp_logic import mcp_decision # type: ignore

# Step 1: Simulated user input
user_input = "I want to file a harassment petition against Ali Raza that happened at my workplace last Friday."

# Step 2: Classify the user input
mode = classify_user_input(user_input)
print(f"\n📌 Detected Mode: {mode}\n")

# Step 3: Pretend this info was extracted by LLM (in LangGraph later)
extracted_info = {
    "complainant_name": "Ayesha Khan",
    "accused_name": "Ali Raza",
    "incident_date": "2025-07-05",
    # Intentionally leaving out 'incident_description' to trigger MCP check
    "location": "Karachi"
}

# Step 4: MCP logic to check completeness
mcp_result = mcp_decision(
    user_input=user_input,
    mode=mode,
    extracted_info=extracted_info,
    petition_type="harassment"
)

# Step 5: See what MCP decided
print("🧠 MCP Output:")
print(mcp_result)
