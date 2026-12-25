# AWS Bedrock Streamlit PDF RAG Demo

This project contains one Streamlit program and one requirements file.

## Files

```text
app.py
requirements.txt
data/
  sample_policy.pdf
  sample_project_notes.pdf
```

## What the app does

1. Reads PDFs from the `data` folder.
2. Splits PDF text into chunks.
3. Creates embeddings using Amazon Titan Embeddings V2 through Bedrock.
4. Saves the vector store locally in `vector_store/faiss_index` using FAISS.
5. Lets you choose one of three Bedrock models:
   - Claude 3 Haiku
   - Amazon Nova Lite
   - Meta Llama 3.1 8B Instruct
6. Uses a prompt template to answer questions from retrieved PDF context.

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## AWS setup

Make sure AWS is configured in your system or VS Code terminal:

```bash
aws configure
```

Also make sure your IAM user has Bedrock Runtime permissions and model access is enabled in Amazon Bedrock.
