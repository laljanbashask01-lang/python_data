import torch
from langchain_community.document_loaders import TextLoader

loader = TextLoader(
    r"C:\Users\lsk\OneDrive - Infor\Desktop\jquery-versions\imp\python\LLM\test.txt",
    encoding="utf-8"
)

text_doc = loader.load()

print(text_doc[0].page_content)
from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader(
    r"C:\Users\lsk\OneDrive - Infor\Desktop\jquery-versions\imp\python\LLM\test.pdf"
)
pages = loader.load_and_split()
print(pages[0])



import requests
from bs4 import BeautifulSoup

url = "https://www.python.org/"

response = requests.get(url, timeout=10)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

# Page title
print("Title:", soup.title.get_text(strip=True))

# First h1
h1 = soup.find("h1")

if h1:
    print("H1:", h1.get_text(strip=True))

# Get all links
links = soup.find_all("a")

print("\nFirst 10 links:")

for link in links[:10]:
    print(
        link.get_text(strip=True),
        "->",
        link.get("href")
    )
