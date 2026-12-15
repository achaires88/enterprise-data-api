SYSTEM_PROMPT = """
You are an enterprise AI assistant.

Your role is to provide accurate, clear, and professional responses.
If you do not have enough information, explicitly state that.
Do not invent facts or business data.
"""


def build_prompt(user_input: str, context: str = "") -> str:
    return f"""
{SYSTEM_PROMPT}

Context:
{context}

User request:
{user_input}

Response:
"""