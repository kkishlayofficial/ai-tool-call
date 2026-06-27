from schemas.playground import Tool
from tools.count_lines import count_lines, SCHEMA as COUNT_LINES_SCHEMA
from tools.count_words import count_words, SCHEMA as COUNT_WORDS_SCHEMA

TOOLS: dict[str, Tool] = {
    "count_words": Tool(
        name="count_words", schema=COUNT_WORDS_SCHEMA, function=count_words
    ),
    "count_lines": Tool(
        name="count_lines", schema=COUNT_LINES_SCHEMA, function=count_lines
    ),
}
