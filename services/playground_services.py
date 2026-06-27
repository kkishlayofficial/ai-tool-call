from tool_registry import TOOLS
import json


def execute_tool(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name

        arguments = json.loads(tool_call.function.arguments)

        tool = TOOLS[tool_name]

        result = {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": str(tool.function(**arguments)),
        }

        results.append(result)
    return results
