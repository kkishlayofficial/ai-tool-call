SCHEMA = {
    "type": "function",
    "function": {
        "name": "count_words",
        "description": "Count total words of the given input.",
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "The input text."}
            },
            "required": ["text"],
        },
    },
}


def count_words(text: str) -> int:
    return len([item for item in text.strip().split()])
