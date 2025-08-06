from app.langGraph_logic.mcp_logic import merge_extracted_fields

# Simulated chat memory from MongoDB
test_history = [
    {
        "role": "user",
        "content": "I want to file a harassment complaint."
    },
    {
        "role": "assistant",
        "content": "Please provide the name of the complainant."
    },
    {
        "role": "user",
        "content": "The complainant's name is Ali Khan."
    },
    {
        "role": "system",
        "extracted_fields": {
            "Complainant Name": "Ali Khan"
        }
    },
    {
        "role": "assistant",
        "content": "Thanks. What is the location of the incident?"
    },
    {
        "role": "user",
        "content": "It happened in Lahore."
    },
    {
        "role": "system",
        "extracted_fields": {
            "Location": "Lahore"
        }
    },
    {
        "role": "system",
        "extracted_fields": {
            "Incident Date": "2025-07-20"
        }
    }
]

# Step-by-step merge logic
def step_by_step_merge(history):
    print("🔍 Step-by-step merge checking...\n")
    merged = {}
    for i, item in enumerate(history):
        print(f"--- Step {i+1} ---")
        print("📝 Current message:", item)
        if item.get("role", "").lower() == "system" and "extracted_fields" in item:
            merged.update(item["extracted_fields"])
            print("✅ Merged fields updated:", item["extracted_fields"])
        print("📦 Current merged state:", merged)
        print()
    return merged

# Run test
if __name__ == "__main__":
    final_merged = step_by_step_merge(test_history)
    print("\n✅ Final merged result:", final_merged)

    expected_fields = ["Complainant Name", "Location", "Incident Date"]
    missing = [field for field in expected_fields if field not in final_merged]
    if missing:
        print("❌ Missing fields:", missing)
    else:
        print("🎉 All expected fields found!")
