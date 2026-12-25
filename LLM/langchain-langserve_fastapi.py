import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Set API keys from .env
os.environ['HF_TOKEN'] = os.getenv("HF_TOKEN")

# LangSmith tracing (load_dotenv already pulls these in, set explicitly to be safe)
os.environ['LANGCHAIN_TRACING_V2'] = os.getenv("LANGCHAIN_TRACING_V2", "true")
os.environ['LANGCHAIN_ENDPOINT'] = os.getenv("LANGCHAIN_ENDPOINT", "https://api.smith.langchain.com")
os.environ['LANGCHAIN_API_KEY'] = os.getenv("LANGCHAIN_API_KEY")
os.environ['LANGCHAIN_PROJECT'] = os.getenv("LANGCHAIN_PROJECT", "langchain-chatprompttem")

# Initialize HuggingFace LLM (conversational task for chat models)
endpoint = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V3-0324",
    task="conversational",
    huggingfacehub_api_token=os.getenv("HF_TOKEN")
)
llm = ChatHuggingFace(llm=endpoint)

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to the user queries."),
    ("user", "{input}")
])

# Create chain with output parser
chain = prompt | llm | StrOutputParser()

# Test the chain
response = chain.invoke({"input": "What is the meaning of langgraph?"})
print("Response:", response)
from langserve import add_routes
from fastapi import FastAPI
import uvicorn
app=FastAPI(title='langchain server',version='1.0',description='a simple langchain server')
add_routes(app, chain, path='/chat')

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)

