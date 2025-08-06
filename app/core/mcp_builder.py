from app.core.fake_laws import laws

def build_mcp(user_question: str) -> str:
    if "divorce" in user_question.lower():
        topic = "divorce"
    elif "property" in user_question.lower():
        topic = "property"
    elif "maintenance" in user_question.lower():
        topic = "maintenance"
    else:
        topic = "general"

    law_text = laws.get(topic)
    
    mcp = f"""
    You are a helpful legal assistant trained on Pakistani law.

    Question: {user_question}
    
    Legal Reference: {law_text}

    Based on the law and context, provide a clear and concise answer.
    """
    return mcp
