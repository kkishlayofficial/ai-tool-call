# AI Tool Call Playground

A FastAPI server that demonstrates an agentic LLM loop using [Groq](https://groq.com/) with tool calling. The LLM can invoke registered tools to answer questions that require deterministic computation (e.g. counting lines or words in a text).

## How It Works

1. A `POST /playground` request is received with a `text` and a `query`.
2. The text and query are sent to the LLM with a set of available tools.
3. If the LLM decides to call a tool, the tool is executed and the result is fed back to the LLM.
4. This loop continues until the LLM produces a final text response, which is returned to the client.

## Project Structure

```
.
├── main.py                        # FastAPI app entry point
├── tool_registry.py               # Registers all available tools
├── prompts/
│   └── playground.py              # System prompt and user prompt builder
├── routes/
│   └── playground.py              # POST /playground route
├── schemas/
│   └── playground.py              # Pydantic request schemas
├── services/
│   ├── llm_services.py            # Groq LLM call + agentic loop
│   └── playground_services.py     # Tool execution dispatcher
└── tools/
    ├── count_lines.py             # Tool: count non-empty lines
    └── count_words.py             # Tool: count words
```

## Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd ai-tool-call-playground
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Run the server

```bash
uvicorn main:app --reload
```

The server will be available at `http://localhost:8000`.

## API

### `POST /playground`

**Request body:**

```json
{
  "text": "Your input text here...",
  "query": "How many words are in the text? What does it discuss?"
}
```

**Response:**

```json
"The text contains 42 words. It discusses..."
```

## Adding New Tools

1. Create a new file in `tools/` with a `SCHEMA` dict and a function.
2. Register it in `tool_registry.py`.
