import sys
sys.stdout.reconfigure(encoding="utf-8")

from typing_extensions import TypedDict
from typing import Annotated

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]

graph_builder = StateGraph(State)

import os
from dotenv import load_dotenv

load_dotenv()


from langchain_groq import ChatGroq

model = ChatGroq(model="openai/gpt-oss-120b")

def chatbot(state: State):
    return {
        "messages": [model.invoke(state["messages"])]
    }

graph_builder.add_node("chatbot", chatbot)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()

# Save the graph diagram to a PNG file so it can be viewed outside a notebook
png_bytes = graph.get_graph().draw_mermaid_png()
with open("graph_diagram.png", "wb") as f:
    f.write(png_bytes)
print("Graph diagram saved to graph_diagram.png")

while True:
    q = input("Enter query: ")

    if q.lower() == "exit":
        break

    response = graph.invoke({
        "messages": [("user", q)]
    })

    print(response["messages"][-1].content)