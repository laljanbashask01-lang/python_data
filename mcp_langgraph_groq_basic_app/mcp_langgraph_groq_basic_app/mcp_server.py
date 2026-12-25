"""
Basic MCP Server
Tools exposed:
1. add_numbers(a, b)
2. multiply_numbers(a, b)
3. create_task(title, priority)

Run directly for stdio transport:
    python mcp_server.py
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("basic-mcp-server")

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two integer numbers and return the result."""
    return a + b

@mcp.tool()
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two integer numbers and return the result."""
    return a * b

@mcp.tool()
def create_task(title: str, priority: str = "medium") -> str:
    """Create a simple task item with title and priority."""
    priority = priority.lower().strip()
    if priority not in {"low", "medium", "high"}:
        priority = "medium"
    return f"Task created: {title} | Priority: {priority}"

if __name__ == "__main__":
    # stdio is easiest for local LangGraph integration.
    mcp.run(transport="stdio")
