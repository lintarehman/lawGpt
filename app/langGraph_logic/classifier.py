# from app.gpt_logic.gpt_response import generate_response_from_messages

# def classify_query(user_input: str) -> str:
#     """
#     Use GPT-4o to classify user input into 'legal_chat' or 'petition_drafting'
#     """
#     messages = [
#         {"role": "system", "content": "Classify the user request as either 'legal_chat' or 'petition_drafting'. Just reply with one of these two labels."},
#         {"role": "user", "content": user_input}
#     ]
#     result = generate_response_from_messages(messages)

#     # Fallback handling
#     result = result.lower()
#     if "petition" in result:
#         return "petition_drafting"
#     return "legal_chat"


                                #amm since petition drafting sahi nhi ho rhi thee to we are updating this
 # app/langgraph_logic/classifier.py

from app.langGraph_logic.petition_schema import petition_templates

def classify_user_input(user_input: str) -> dict:
    user_input_lower = user_input.lower()

    # Default mode is legal_chat unless something matches
    result = {
        "mode": "legal_chat",
        "petition_type": None
    }

    # Check if input suggests drafting a petition
    if "file a petition" in user_input_lower or "draft a" in user_input_lower or "i want to" in user_input_lower:
        result["mode"] = "petition_drafting"

        # Try to match petition type from schema
        for petition_type in petition_templates:
            if petition_type in user_input_lower:
                result["petition_type"] = petition_type
                break  # stop on first match

    return result
