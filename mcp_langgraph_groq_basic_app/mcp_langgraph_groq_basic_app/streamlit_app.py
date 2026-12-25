"""
Small UI for the MCP + LangGraph + Groq app

Run:
    streamlit run streamlit_app.py
"""
import asyncio
import streamlit as st
from langgraph_client import ask

st.set_page_config(page_title="MCP + LangGraph + Groq", page_icon="🤖")
st.title("MCP + LangGraph + Groq Basic App")
st.caption("A small demo app where LangGraph calls tools from your MCP server using a Groq model.")

example = "Add 15 and 27, multiply 3 and 9, then create a high priority task called review SHCM login tests"
prompt = st.text_area("Ask the agent", value=example, height=120)

if st.button("Run agent"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Running..."):
            try:
                response = asyncio.run(ask(prompt))
                st.success("Done")
                st.write(response)
            except Exception as exc:
                st.error(str(exc))
                st.info("Check that .env exists and GROQ_API_KEY is valid.")
