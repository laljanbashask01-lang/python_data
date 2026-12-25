import torch
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

# Load variables from .env
load_dotenv()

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

print("Number of chunks:", len(finaldoc))
print("First chunk:", finaldoc[0].page_content)

# 3. Create local embedding model (no API needed)
embeddings_model = SentenceTransformer('all-MiniLM-L6-v2')

# 4. Convert chunks to embeddings
texts = [doc.page_content for doc in finaldoc]

vectors = embeddings_model.encode(texts)

# 5. Check embeddings
print("Number of vectors:", len(vectors))
print("First vector shape:", vectors[0].shape)
print("First 5 values of first vector:", vectors[0][:5])
