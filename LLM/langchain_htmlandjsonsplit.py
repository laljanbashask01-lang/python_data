from langchain_text_splitters import (
    HTMLHeaderTextSplitter,
    RecursiveJsonSplitter
)


# ==================================================
# 1. HTML SPLITTING
# ==================================================

html_data = """
<html>
<body>

<h1>Artificial Intelligence</h1>
<p>AI allows machines to perform intelligent tasks.</p>

<h2>Machine Learning</h2>
<p>Machine learning allows computers to learn from data.</p>

<h2>Deep Learning</h2>
<p>Deep learning uses neural networks.</p>

</body>
</html>
"""

headers = [
    ("h1", "Main Topic"),
    ("h2", "Sub Topic")
]

html_splitter = HTMLHeaderTextSplitter(
    headers_to_split_on=headers
)

html_chunks = html_splitter.split_text(html_data)

print("===== HTML CHUNKS =====")

for chunk in html_chunks:
    print("Content:", chunk.page_content)
    print("Metadata:", chunk.metadata)
    print()


# ==================================================
# 2. JSON SPLITTING
# ==================================================

json_data = {
    "employee": {
        "name": "John",
        "department": "IT",
        "skills": [
            "Python",
            "Java",
            "LangChain"
        ]
    },
    "project": {
        "name": "AI Assistant",
        "technology": "Gemini"
    }
}

json_splitter = RecursiveJsonSplitter(
    max_chunk_size=100
)

json_chunks = json_splitter.split_json(json_data)

print("===== JSON CHUNKS =====")

for chunk in json_chunks:
    print(chunk)
    print()