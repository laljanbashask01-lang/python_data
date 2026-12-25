# MCP + LangGraph + Groq Basic App

This is a small starter application that demonstrates:

- Creating a basic MCP server
- Exposing MCP tools
- Creating a LangGraph client
- Using a Groq model through `langchain-groq`
- Running a simple Streamlit UI

## Project structure

```text
mcp_langgraph_groq_basic_app/
├── mcp_server.py         # MCP server with tools
├── langgraph_client.py   # LangGraph client that calls MCP tools
├── streamlit_app.py      # Optional UI
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

```bash
python -m venv .venv
```

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### macOS/Linux

```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Create your env file:

```bash
cp .env.example .env
```

Then edit `.env` and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

## Run command-line client

```bash
python langgraph_client.py
```

Try this prompt:

```text
Add 10 and 25, multiply 6 and 7, then create a high priority task called test employee profile page
```

## Run Streamlit UI

```bash
streamlit run streamlit_app.py
```

## How it works

1. `mcp_server.py` exposes simple tools using MCP.
2. `langgraph_client.py` starts that MCP server locally with stdio transport.
3. `MultiServerMCPClient` loads MCP tools.
4. LangGraph creates a ReAct agent with those tools.
5. Groq powers the model response.
6. The agent decides when to call MCP tools and returns the final answer.

## Add your own tool

In `mcp_server.py`, add a new function with `@mcp.tool()`:

```python
@mcp.tool()
def uppercase_text(text: str) -> str:
    """Convert text to uppercase."""
    return text.upper()
```

Then run the client again and ask:

```text
Convert hello shcm to uppercase
```

## Notes

- Do not commit your `.env` file.
- Keep API keys private.
- For enterprise use, avoid exposing confidential source code, credentials, customer data, or internal business logic through public MCP servers.
