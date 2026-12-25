import torch  # noqa: F401  (import first so its DLLs load before other libs)
import os
from dotenv import load_dotenv

import streamlit as st

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEndpointEmbeddings, HuggingFaceEndpoint, ChatHuggingFace
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain

load_dotenv()

# ---- Environment ----
os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN", "")
os.environ["LANGCHAIN_TRACING_V2"] = os.getenv("LANGCHAIN_TRACING_V2", "true")
os.environ["LANGCHAIN_ENDPOINT"] = os.getenv("LANGCHAIN_ENDPOINT", "https://api.smith.langchain.com")
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT", "langchain-rag-streamlit")

DOC_PATH = r"C:\Users\lsk\OneDrive - Infor\Desktop\jquery-versions\imp\python\LLM\test.txt"


# ---- Build the RAG chain once and cache it ----
@st.cache_resource(show_spinner="Loading documents and building the vector store...")
def build_rag_chain():
    # 1. Load document
    loader = TextLoader(DOC_PATH, encoding="utf-8")
    text_doc = loader.load()

    # 2. Split into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
        is_separator_regex=False,
    )
    final_docs = text_splitter.split_documents(text_doc)

    # 3. Embeddings (API-based, no local torch) + FAISS vector store
    hf_token = os.getenv("HF_TOKEN")
    embeddings = HuggingFaceEndpointEmbeddings(
        model="sentence-transformers/all-MiniLM-L6-v2",
        huggingfacehub_api_token=hf_token,
    )
    vec_db = FAISS.from_documents(final_docs, embeddings)
    retriever = vec_db.as_retriever(search_kwargs={"k": 4})

    # 4. Chat LLM (conversational task via HF router)
    endpoint = HuggingFaceEndpoint(
        repo_id="deepseek-ai/DeepSeek-V3-0324",
        task="conversational",
        huggingfacehub_api_token=hf_token,
    )
    llm = ChatHuggingFace(llm=endpoint)

    # 5. Prompt that grounds answers in retrieved context
    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are a helpful assistant. Answer the question using ONLY the "
         "context below. If the answer is not in the context, say you don't know.\n\n"
         "<context>\n{context}\n</context>"),
        ("user", "{input}"),
    ])

    # 6. Document chain (stuffs retrieved docs into the prompt)
    document_chain = create_stuff_documents_chain(llm, prompt)

    # 7. Retrieval chain (retriever -> document chain)
    retrieval_chain = create_retrieval_chain(retriever, document_chain)
    return retrieval_chain


# ---- Streamlit chatbot UI ----
st.set_page_config(page_title="RAG Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 RAG Chatbot")
st.caption("Ask questions about your document. Answers are grounded in retrieved context.")
st.divider()

rag_chain = build_rag_chain()

# Keep chat history in session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your question...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = rag_chain.invoke({"input": user_input})
            answer = result["answer"]
            st.markdown(answer)

            # Show the retrieved source chunks
            with st.expander("📄 Sources used"):
                for i, doc in enumerate(result.get("context", []), start=1):
                    st.markdown(f"**Chunk {i}**")
                    st.caption(doc.page_content)

    st.session_state.messages.append({"role": "assistant", "content": answer})
