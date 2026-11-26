
import os
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


def get_rag_answer(vector_store, question):

    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
    except Exception:
        api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("Google API Key not found!")

    retrieved_docs = vector_store.similarity_search(
        question,
        k=3
    )

    context = ""

    for doc in retrieved_docs:
        context += (
            f"\nSource: {doc.metadata['source']}, "
            f"Page: {doc.metadata['page']}\n"
            f"{doc.page_content}\n"
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are a helpful PDF Question Answering Assistant.

Answer using ONLY the provided PDF context.

If the answer is not available in the context,
clearly say that the information is not available
in the uploaded PDF.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    answer = response.text

    sources = []

    for doc in retrieved_docs:

        source_info = {
            "source": doc.metadata["source"],
            "page": doc.metadata["page"]
        }

        if source_info not in sources:
            sources.append(source_info)

    return answer, sources
