import os
from pathlib import Path

import boto3
import streamlit as st
from dotenv import load_dotenv
from langchain_aws import BedrockEmbeddings, ChatBedrockConverse
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter

# ==========================================================
# AWS Bedrock Streamlit RAG App
# Flow:
# 1. Data ingestion from PDFs in data folder
# 2. Chunk PDFs
# 3. Generate embeddings using Amazon Titan Embeddings
# 4. Store vectors locally using FAISS
# 5. Ask question
# 6. Retrieve context
# 7. Use prompt template
# 8. Get answer from selected Bedrock model
# ==========================================================

load_dotenv()

DATA_DIR = Path("data")
VECTOR_STORE_DIR = Path("vector_store/faiss_index")
DEFAULT_REGION = os.getenv("AWS_REGION", "us-east-1")
EMBEDDING_MODEL_ID = os.getenv("BEDROCK_EMBEDDING_MODEL_ID", "amazon.titan-embed-text-v2:0")

# Three Bedrock chat models. Make sure model access is enabled in AWS Bedrock console.
MODEL_OPTIONS = {
    "Claude 3 Haiku": "anthropic.claude-3-haiku-20240307-v1:0",
    "Amazon Nova Lite": "amazon.nova-lite-v1:0",
    "Meta Llama 3.1 8B Instruct": "meta.llama3-1-8b-instruct-v1:0",
}

PROMPT_TEMPLATE = """
You are a helpful RAG assistant. Answer the user's question using only the context below.
If the answer is not present in the context, say: "I don't know based on the provided PDFs."

Context:
{context}

Question:
{question}

Answer in a clear, step-by-step way:
"""


def get_bedrock_runtime_client(region_name: str):
    """Create Bedrock Runtime client using your configured AWS credentials."""
    return boto3.client("bedrock-runtime", region_name=region_name)


def get_embeddings(region_name: str):
    """Amazon Titan Embeddings model through Bedrock."""
    client = get_bedrock_runtime_client(region_name)
    return BedrockEmbeddings(
        client=client,
        model_id=EMBEDDING_MODEL_ID,
    )


def load_pdf_documents(data_dir: Path):
    """Load all PDF files from data folder."""
    pdf_files = sorted(data_dir.glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError("No PDF files found in data folder.")

    documents = []
    for pdf_file in pdf_files:
        loader = PyPDFLoader(str(pdf_file))
        documents.extend(loader.load())
    return documents


def split_documents(documents):
    """Split PDF pages into smaller chunks for embedding."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ".", " ", ""],
    )
    return splitter.split_documents(documents)


def ingest_and_save_vector_store(region_name: str):
    """
    Data ingestion pipeline:
    PDFs -> Documents -> Chunks -> Embeddings -> FAISS local vector store
    """
    documents = load_pdf_documents(DATA_DIR)
    chunks = split_documents(documents)
    embeddings = get_embeddings(region_name)

    vector_store = FAISS.from_documents(chunks, embeddings)
    VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)
    vector_store.save_local(str(VECTOR_STORE_DIR))

    return len(documents), len(chunks), str(VECTOR_STORE_DIR)


def load_vector_store(region_name: str):
    """Load local FAISS vector store from disk."""
    if not VECTOR_STORE_DIR.exists():
        raise FileNotFoundError("Vector store not found. Click 'Ingest PDFs' first.")

    embeddings = get_embeddings(region_name)
    return FAISS.load_local(
        str(VECTOR_STORE_DIR),
        embeddings,
        allow_dangerous_deserialization=True,
    )


def get_llm(model_id: str, region_name: str, temperature: float, max_tokens: int):
    """Create selected Bedrock chat model using Converse API wrapper."""
    return ChatBedrockConverse(
        model=model_id,
        region_name=region_name,
        temperature=temperature,
        max_tokens=max_tokens,
    )


def format_docs(docs):
    """Convert retrieved documents into prompt context."""
    formatted = []
    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "unknown")
        formatted.append(f"Source {i}: {source}, page {page}\n{doc.page_content}")
    return "\n\n".join(formatted)


def answer_question(question: str, model_id: str, region_name: str, temperature: float, max_tokens: int, top_k: int):
    """Retrieve context, apply prompt template, and get model response."""
    vector_store = load_vector_store(region_name)
    retriever = vector_store.as_retriever(search_kwargs={"k": top_k})
    docs = retriever.invoke(question)

    context = format_docs(docs)
    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"],
    )

    llm = get_llm(model_id, region_name, temperature, max_tokens)
    chain = prompt | llm | StrOutputParser()
    answer = chain.invoke({"context": context, "question": question})

    return answer, docs


# ========================= Streamlit UI =========================

st.set_page_config(page_title="AWS Bedrock PDF RAG", page_icon="📄", layout="wide")
st.title("📄 AWS Bedrock PDF RAG App")
st.caption("PDF ingestion, Titan embeddings, local FAISS vector store, prompt template, and Bedrock model response.")

with st.sidebar:
    st.header("Settings")
    region_name = st.text_input("AWS Region", value=DEFAULT_REGION)
    selected_model_name = st.selectbox("Choose Bedrock Model", list(MODEL_OPTIONS.keys()))
    selected_model_id = MODEL_OPTIONS[selected_model_name]
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.2, step=0.1)
    max_tokens = st.slider("Max Tokens", min_value=128, max_value=2048, value=700, step=128)
    top_k = st.slider("Retrieved Chunks", min_value=1, max_value=8, value=4)

    st.markdown("---")
    st.write("**Embedding model**")
    st.code(EMBEDDING_MODEL_ID)
    st.write("**Selected response model**")
    st.code(selected_model_id)

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("1. Data Ingestion")
    st.write("Put your PDF files inside the `data` folder, then click below.")

    if st.button("Ingest PDFs and Save Local Vector Store", type="primary"):
        try:
            pages, chunks, saved_path = ingest_and_save_vector_store(region_name)
            st.success(f"Ingestion completed. Pages loaded: {pages}. Chunks created: {chunks}.")
            st.info(f"Vector store saved locally at: {saved_path}")
        except Exception as e:
            st.error(f"Ingestion failed: {e}")

    st.markdown("---")
    st.subheader("Project Folders")
    st.code("data/                 # input PDFs\nvector_store/faiss_index/ # local FAISS DB after ingestion")

with col2:
    st.subheader("2. Ask Questions")
    question = st.text_area(
        "Ask anything from your PDFs",
        value="Summarize the key points from these PDFs.",
        height=100,
    )

    if st.button("Get Response"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner("Retrieving context and calling Amazon Bedrock..."):
                    answer, source_docs = answer_question(
                        question=question,
                        model_id=selected_model_id,
                        region_name=region_name,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        top_k=top_k,
                    )

                st.subheader("Answer")
                st.write(answer)

                with st.expander("Retrieved Source Chunks"):
                    for i, doc in enumerate(source_docs, start=1):
                        st.markdown(f"**Chunk {i}**")
                        st.write(doc.page_content)
                        st.caption(str(doc.metadata))
            except Exception as e:
                st.error(f"Response failed: {e}")

st.markdown("---")
st.subheader("How to Run")
st.code("pip install -r requirements.txt\nstreamlit run app.py", language="bash")

st.warning(
    "Important: Your IAM user must have Bedrock permissions and model access enabled for the selected models. "
    "If a model is not enabled in your AWS account or region, choose another model or enable access in Bedrock."
)
