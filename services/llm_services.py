from groq import Groq, APIError
import os
from prompts.playground import SYSTEM_PROMPT, generate_user_prompt
from tool_registry import TOOLS
from dotenv import load_dotenv
from fastapi import HTTPException, status
from services.playground_services import execute_tool

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


def generate_llm_response(messages):
    response = client.chat.completions.create(
        model="qwen/qwen3.6-27b",
        messages=messages,
        tools=[tool.schema for tool in TOOLS.values()],
        parallel_tool_calls=True,
        temperature=0.6,
        max_tokens=4000,
    )
    return response


async def generate_response(text: str, query: str):
    try:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": generate_user_prompt(text, query)},
        ]

        response = generate_llm_response(messages)

        while True:
            message = response.choices[0].message
            if not message.tool_calls:
                return message.content
            #             print(f'''
            # -------------------------
            # {message.tool_calls}
            # -------------------------
            # length = {len(message.tool_calls)}
            # -------------------------
            #                   ''')
            results = execute_tool(message.tool_calls)
            messages.append(message)
            print("-------------------------------")
            print(messages)
            print("-------------------------------")
            messages.extend(results)
            response = generate_llm_response(messages)
            print("-------------------------------")
            print(messages)
            print("-------------------------------")

    except APIError as e:
        print(f"APIError: {type(e).__name__}: {e}")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
