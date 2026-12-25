import os
from dotenv import load_dotenv

from typing import Annotated, TypedDict

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

# ----------------------------------
# LLM
# ----------------------------------

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

# ----------------------------------
# MEMORY STORE
# ----------------------------------

user_memory = {}

# ----------------------------------
# TOOLS
# ----------------------------------

@tool
def save_name(name: str) -> str:
    """Save user's name."""
    user_memory["name"] = name
    return f"Saved name {name}"

@tool
def get_name() -> str:
    """Get user's stored name."""
    return user_memory.get("name", "No name saved")

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@tool
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


tools = [
    save_name,
    get_name,
    add_numbers,
    multiply_numbers
]

llm_with_tools = llm.bind_tools(tools)

# ----------------------------------
# STATE
# ----------------------------------

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# ----------------------------------
# CHATBOT NODE
# ----------------------------------

def chatbot(state: AgentState):

    response = llm_with_tools.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }

# ----------------------------------
# ROUTER
# ----------------------------------

def route_tools(state: AgentState):

    last_message = state["messages"][-1]

    if hasattr(last_message, "tool_calls"):
        if len(last_message.tool_calls) > 0:
            return "tools"

    return END

# ----------------------------------
# TOOL NODE
# ----------------------------------

tool_node = ToolNode(tools)

# ----------------------------------
# GRAPH
# ----------------------------------

builder = StateGraph(AgentState)

builder.add_node(
    "chatbot",
    chatbot
)

builder.add_node(
    "tools",
    tool_node
)

builder.add_edge(
    START,
    "chatbot"
)

builder.add_conditional_edges(
    "chatbot",
    route_tools
)

builder.add_edge(
    "tools",
    "chatbot"
)

# ----------------------------------
# MEMORY
# ----------------------------------

memory = MemorySaver()

graph = builder.compile(
    checkpointer=memory
)

# ----------------------------------
# CHAT LOOP
# ----------------------------------

config = {
    "configurable": {
        "thread_id": "basha"
    }
}

print("\nAgent Started")
print("Type exit to quit\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                ("user", user_input)
            ]
        },
        config=config
    )

    print(
        "\nAgent:",
        result["messages"][-1].content
    )
    print()