SCHEMA = {
    "type": "function",
    "function": {
        "name": "count_lines",
        "description": "Count the lines of the given input.",
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "The input text."},
            },
            "required": ["text"],
        },
    },
}


def count_lines(text: str) -> int:
    return len([line for line in text.splitlines() if line.strip()])
