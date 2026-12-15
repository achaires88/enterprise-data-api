from llm.prompts.templates import build_prompt


def test_build_prompt_includes_system_prompt():
    prompt = build_prompt("Explain RAG")

    assert "enterprise AI assistant" in prompt
    assert "Do not invent facts or business data" in prompt


def test_build_prompt_includes_user_input():
    prompt = build_prompt("Explain RAG")

    assert "Explain RAG" in prompt


def test_build_prompt_includes_context():
    prompt = build_prompt(
        user_input="Explain this sales order",
        context="Sales Order 0001200350 was delivered.",
    )

    assert "Sales Order 0001200350 was delivered." in prompt
    assert "Explain this sales order" in prompt