import os
import re
import requests
import streamlit as st
import validators

from bs4 import BeautifulSoup
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter


load_dotenv()


# -----------------------------
# 1. Streamlit page setup
# -----------------------------
st.set_page_config(
    page_title="YouTube and Website Summarizer",
    page_icon="🧠",
    layout="wide"
)

st.title("YouTube and Website Content Summarization App")
st.write(
    "Paste a YouTube video URL or website URL. "
    "The app extracts text content and summarizes it using LangChain and Groq."
)


# -----------------------------
# 2. Sidebar inputs
# -----------------------------
st.sidebar.header("Configuration")

groq_api_key = st.sidebar.text_input(
    "Enter Groq API Key",
    type="password",
    value=os.getenv("GROQ_API_KEY", "")
)

model_name = st.sidebar.selectbox(
    "Select Groq Model",
    [
        "llama-3.1-8b-instant",
        "llama-3.3-70b-versatile",
        "gemma2-9b-it"
    ]
)

summary_style = st.sidebar.selectbox(
    "Summary Style",
    [
        "Short Summary",
        "Detailed Summary",
        "Bullet Points",
        "Key Points with Action Items"
    ]
)


# -----------------------------
# 3. Helper: Check YouTube URL
# -----------------------------
def is_youtube_url(url: str) -> bool:
    youtube_patterns = [
        r"youtube\.com/watch\?v=",
        r"youtu\.be/",
        r"youtube\.com/shorts/"
    ]

    return any(re.search(pattern, url) for pattern in youtube_patterns)


# -----------------------------
# 4. Helper: Extract YouTube video ID
# -----------------------------
def extract_youtube_video_id(url: str) -> str:
    patterns = [
        r"v=([^&]+)",
        r"youtu\.be/([^?&]+)",
        r"shorts/([^?&]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    return ""


# -----------------------------
# 5. Load YouTube transcript
# -----------------------------
def load_youtube_transcript(url: str) -> str:
    video_id = extract_youtube_video_id(url)

    if not video_id:
        raise ValueError("Could not extract YouTube video ID from URL.")

    ytt_api = YouTubeTranscriptApi()
    transcript_list = ytt_api.list(video_id)

    # Try to find any available transcript
    try:
        transcript = transcript_list.find_transcript(['en', 'en-IN', 'en-US', 'en-GB'])
    except Exception:
        # Fallback: just pick the first available transcript
        transcript = next(iter(transcript_list))

    fetched = transcript.fetch()
    transcript_text = " ".join(snippet.text for snippet in fetched)

    return transcript_text


# -----------------------------
# 6. Load website text
# -----------------------------
def load_website_text(url: str) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 Windows NT 10.0 Win64 x64 "
            "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unnecessary sections
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    text = soup.get_text(separator=" ")

    # Clean extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# -----------------------------
# 7. Split long text into chunks
# -----------------------------
def split_text_into_chunks(text: str):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=4000,
        chunk_overlap=400
    )

    chunks = splitter.split_text(text)
    return chunks


# -----------------------------
# 8. Create Groq LLM
# -----------------------------
def get_llm(api_key: str, selected_model: str):
    if not api_key:
        raise ValueError("Groq API key is missing.")

    llm = ChatGroq(
        groq_api_key=api_key,
        model=selected_model,
        temperature=0.2
    )

    return llm


# -----------------------------
# 9. Summarize one chunk
# -----------------------------
def summarize_chunk(llm, chunk: str, style: str) -> str:
    prompt = ChatPromptTemplate.from_template(
        """
        You are a helpful AI assistant.

        Summarize the following content in this style: {style}

        Rules:
        - Keep the summary clear and easy to understand.
        - Do not add information that is not present in the content.
        - If the content contains steps, keep them in order.
        - If the content is technical, explain it simply.

        Content:
        {content}
        """
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "style": style,
            "content": chunk
        }
    )

    return response.content


# -----------------------------
# 10. Combine chunk summaries
# -----------------------------
def create_final_summary(llm, partial_summaries, style: str) -> str:
    combined_text = "\n\n".join(partial_summaries)

    prompt = ChatPromptTemplate.from_template(
        """
        You are a summarization expert.

        Below are partial summaries from a long YouTube video or website.

        Create one final summary using this style: {style}

        Final summary requirements:
        - Start with a short title.
        - Then provide a clean summary.
        - Include important points.
        - Avoid repeated points.
        - Do not invent anything outside the given content.

        Partial summaries:
        {combined_text}
        """
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "style": style,
            "combined_text": combined_text
        }
    )

    return response.content


# -----------------------------
# 11. Main summarization function
# -----------------------------
def summarize_url(url: str, api_key: str, selected_model: str, style: str):
    if not validators.url(url):
        raise ValueError("Please enter a valid URL.")

    if is_youtube_url(url):
        source_type = "YouTube Video"
        raw_text = load_youtube_transcript(url)
    else:
        source_type = "Website"
        raw_text = load_website_text(url)

    if not raw_text or len(raw_text) < 100:
        raise ValueError("Not enough text content found to summarize.")

    llm = get_llm(api_key, selected_model)

    chunks = split_text_into_chunks(raw_text)

    partial_summaries = []

    for index, chunk in enumerate(chunks, start=1):
        st.write(f"Summarizing chunk {index} of {len(chunks)}...")
        chunk_summary = summarize_chunk(llm, chunk, style)
        partial_summaries.append(chunk_summary)

    if len(partial_summaries) == 1:
        final_summary = partial_summaries[0]
    else:
        final_summary = create_final_summary(llm, partial_summaries, style)

    return source_type, raw_text, final_summary


# -----------------------------
# 12. Streamlit UI
# -----------------------------
url = st.text_input(
    "Enter YouTube video URL or website URL",
    placeholder="Example: https://www.youtube.com/watch?v=..."
)

if st.button("Summarize Content"):
    if not groq_api_key:
        st.error("Please enter your Groq API key in the sidebar.")
    elif not url:
        st.error("Please enter a YouTube or website URL.")
    else:
        try:
            with st.spinner("Extracting and summarizing content..."):
                source_type, raw_text, final_summary = summarize_url(
                    url=url,
                    api_key=groq_api_key,
                    selected_model=model_name,
                    style=summary_style
                )

            st.success(f"Summary generated from: {source_type}")

            st.subheader("Final Summary")
            st.write(final_summary)

            with st.expander("View Extracted Raw Text"):
                st.write(raw_text[:10000])

        except Exception as e:
            st.error("Something went wrong.")
            st.exception(e)


# -----------------------------
# 13. Help section
# -----------------------------
st.divider()

st.header("How This App Works")

st.markdown(
    """
    ### Flow

    ```text
    User enters URL
          |
          v
    App checks URL type
          |
          |-- YouTube URL  -> Extract transcript
          |
          |-- Website URL  -> Extract page text
          |
          v
    Split long text into chunks
          |
          v
    Summarize each chunk using Groq
          |
          v
    Combine chunk summaries
          |
          v
    Display final summary in Streamlit
    ```

    ### Notes

    - YouTube summarization works only when a transcript is available.
    - Some websites block automated text extraction.
    - Use public or practice content for learning.
    - Do not paste confidential company data into unapproved tools.
    """
)