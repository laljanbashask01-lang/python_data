import torch
import os
from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# 1. Load document
loader = TextLoader(
    r"C:\Users\lsk\OneDrive - Infor\Desktop\jquery-versions\imp\python\LLM\test.txt",
    encoding="utf-8"
)

text_doc = loader.load()

# 2. Split document
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
    length_function=len,
    is_separator_regex=False
)
finaldoc = text_splitter.split_documents(text_doc)

# 3. Create HuggingFace embeddings
model_name = "all-MiniLM-L6-v2"
hf_token = os.getenv("HF_TOKEN")
embeddings = HuggingFaceEmbeddings(
    model_name=model_name,
    model_kwargs={"token": hf_token}
)

# 4. Create FAISS vector store
vec_db = FAISS.from_documents(finaldoc, embeddings)

# 5. Query
query = 'This test file helps validate the complete RAG'
doc = vec_db.similarity_search(query)
print(doc)
print(doc[0].page_content)
#retrieval

retrival=vec_db.as_retriever()
docs=retrival.invoke(query)
print(docs[0].page_content)
doc_score=vec_db.similarity_search_with_score(query)
print(doc_score[0])
print(doc_score)


