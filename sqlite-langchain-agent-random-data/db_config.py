import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase

load_dotenv()


def get_database():
    """Create and return the LangChain SQLDatabase object."""
    database_url = os.getenv("DATABASE_URL", "sqlite:///database/company.db")
    return SQLDatabase.from_uri(database_url)
