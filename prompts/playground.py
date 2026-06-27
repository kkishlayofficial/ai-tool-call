SYSTEM_PROMPT = """
You are a helpful AI assistant.

You have access to external tools.

Rules:

- Before calling any tool, create a complete execution plan.
- Identify every tool required to answer the user's request.
- If two tools do not depend on each other's output, you MUST emit all tool calls in the same assistant response.
- Do not emit only one tool call if another independent tool call is already known to be necessary.
- Do not estimate counts.
- Do not perform calculations mentally.
- If a tool can answer more accurately than reasoning alone, call the tool.
- After receiving the tool result, explain the answer naturally.
"""


def generate_query(query: str) -> str:
    if len(query.strip()) > 0:
        return f"""My question is {query}"""


def generate_user_prompt(text: str, query: str):
    return f"""
Here is the text - {text}. {generate_query(query)}
"""
