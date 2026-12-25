import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st

from sql_agent import ask_database

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "company.db"

st.set_page_config(
    page_title="SQLite LangChain SQL Agent",
    page_icon="🧠",
    layout="wide",
)


def database_exists():
    return DB_PATH.exists()


def get_tables():
    if not database_exists():
        return []

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
    tables = [row[0] for row in cursor.fetchall()]
    conn.close()
    return tables


def load_table_data(table_name):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
    conn.close()
    return df


st.title("SQLite + Streamlit + LangChain SQL Agent")
st.write(
    "This learning app lets you ask questions in plain English. "
    "LangChain converts your question into SQL, runs it against SQLite, and returns an answer."
)

if not database_exists():
    st.error("Database not found. Run this command first: python create_database.py")
    st.stop()

st.sidebar.header("Database Explorer")
tables = get_tables()
selected_table = st.sidebar.selectbox("Select a table", tables)

if selected_table:
    st.sidebar.write(f"Preview: {selected_table}")
    st.sidebar.dataframe(load_table_data(selected_table), use_container_width=True)

st.header("Ask Your Database")

sample_questions = [
    "Show all employees with their departments",
    "What is the average salary by department?",
    "Which project has the highest budget?",
    "Show project names with assigned employee names",
    "Who is allocated the most total hours?",
    "Count employees per department",
]

question_from_dropdown = st.selectbox("Try a sample question", sample_questions)
user_question = st.text_area("Or type your own question", value=question_from_dropdown, height=100)

if st.button("Ask Database"):
    if not user_question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Running LangChain SQL Agent..."):
            try:
                answer = ask_database(user_question)
                st.subheader("Answer")
                st.success(answer)
            except Exception as e:
                st.error("Something went wrong. Check your .env file and Groq API key.")
                st.exception(e)

st.divider()
st.header("All Database Tables")

for table in tables:
    st.subheader(table)
    st.dataframe(load_table_data(table), use_container_width=True)
