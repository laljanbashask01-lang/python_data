import torch
from langchain_community.document_loaders import TextLoader

loader = TextLoader(
    r"C:\Users\lsk\OneDrive - Infor\Desktop\jquery-versions\imp\python\LLM\test.txt",
    encoding="utf-8"
)

text_doc = loader.load()

print(text_doc[0].page_content)
from langchain_text_splitters import RecursiveCharacterTextSplitter
text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
    length_function=len,
    is_separator_regex=False,)
finaldoc=text_splitter.split_documents(text_doc)
print(finaldoc[0])
