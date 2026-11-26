
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load API Key
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


def get_rag_answer(vector_store, question):

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("Google API Key not found!")

    # Search relevant PDF content
    retrieved_docs = vector_store.similarity_search(
        question,
        k=3
    )

    # Prepare context
    context = ""

    for doc in retrieved_docs:
        context += (
            f"\nSource: {doc.metadata['source']}, "
            f"Page: {doc.metadata['page']}\n"
            f"{doc.page_content}\n"
        )

    # Create Gemini client
    client = genai.Client(api_key=api_key)

    # Prepare prompt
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

    # Generate answer
    response = client.models.generate_content(
       model="gemini-3.5-flash-lite",
        contents=prompt
    )

    answer = response.text

    # Collect sources
    sources = []

    for doc in retrieved_docs:

        source_info = {
            "source": doc.metadata["source"],
            "page": doc.metadata["page"]
        }

        if source_info not in sources:
            sources.append(source_info)

    return answer, sources
