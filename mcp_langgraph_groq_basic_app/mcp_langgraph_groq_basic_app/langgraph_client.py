"""
LangGraph MCP Client using Groq

This client starts the local MCP server over stdio, loads its tools,
and gives those tools to a LangGraph ReAct agent powered by Groq.

Run:
    python langgraph_client.py
"""
import asyncio
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

load_dotenv()

async def build_agent():
    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    model = ChatGroq(model=model_name, temperature=0)

    client = MultiServerMCPClient(
        {
            "basic_tools": {
                "command": "python",
                "args": ["mcp_server.py"],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()
    agent = create_react_agent(model, tools)
    return agent

async def ask(question: str) -> str:
    agent = await build_agent()
    result = await agent.ainvoke({"messages": [("user", question)]})
    return result["messages"][-1].content

async def main():
    print("MCP + LangGraph + Groq basic client")
    print("Try: add 10 and 25, then create a high priority task called test login page")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit", "q"}:
            break
        answer = await ask(question)
        print(f"Agent: {answer}")

if __name__ == "__main__":
    asyncio.run(main())
