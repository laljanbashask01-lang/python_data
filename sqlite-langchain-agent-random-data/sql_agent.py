import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent

from db_config import get_database

load_dotenv()


def get_llm():
    """Create Groq chat model."""
    groq_api_key = os.getenv("GROQ_API_KEY")

    if not groq_api_key:
        raise ValueError("GROQ_API_KEY is missing. Add it in your .env file.")

    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        groq_api_key=groq_api_key,
    )


def create_agent():
    """Create LangChain SQL Agent using SQLDatabaseToolkit."""
    db = get_database()
    llm = get_llm()

    toolkit = SQLDatabaseToolkit(db=db, llm=llm)

    agent_executor = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        verbose=True,
        agent_type="openai-tools",
        handle_parsing_errors=True,
        max_iterations=10,
    )

    return agent_executor


def ask_database(question: str):
    """Ask a natural language question to the SQL agent."""
    agent = create_agent()
    response = agent.invoke({"input": question})
    return response["output"]


if __name__ == "__main__":
    print(ask_database("Show all employees with their departments"))
