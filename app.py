
import streamlit as st
import os

from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store, rebuild_vector_store
from src.rag_pipeline import get_rag_answer

from src.supabase_storage import (
    upload_pdf,
    list_pdfs,
    download_pdf,
    delete_pdf
)
# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="RAG AI Assistant",
    page_icon="📚",
    layout="wide"
)


# ---------------- SESSION STATE ----------------

defaults = {
    "vector_store": None,
    "chat_history": [],
    "processed_files": [],
    "all_documents": [],
    "theme": "dark",
    "documents_loaded": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- THEME ----------------

def apply_theme():

    if st.session_state.theme == "dark":

        bg = "#0E1117"
        card = "#1B2230"
        text = "#F5F7FA"
        muted = "#AAB4C3"
        accent = "#7C83FD"

    else:

        bg = "#F5F7FB"
        card = "#FFFFFF"
        text = "#182230"
        muted = "#667085"
        accent = "#5558E8"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {bg};
            color: {text};
        }}

        [data-testid="stSidebar"] {{
            background-color: {card};
        }}

        .main-title {{
            font-size: 36px;
            font-weight: 800;
            color: {accent};
        }}

        .subtitle {{
            color: {muted};
            font-size: 16px;
        }}

        .custom-card {{
            background-color: {card};
            padding: 22px;
            border-radius: 14px;
            border: 1px solid {muted}44;
            margin-bottom: 15px;
        }}

        .stButton > button {{
            border-radius: 9px;
            font-weight: 600;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


apply_theme()
# ---------------- LOAD SAVED PDFs ----------------

if not st.session_state.documents_loaded:

    try:

        with st.spinner("Loading saved documents..."):

            saved_files = list_pdfs()

            for saved_file in saved_files:

                file_name = saved_file["name"]

                if file_name in st.session_state.processed_files:
                    continue

                file_bytes = download_pdf(file_name)

                os.makedirs("data/uploaded_pdfs", exist_ok=True)

                file_path = os.path.join(
                    "data",
                    "uploaded_pdfs",
                    file_name
                )

                with open(file_path, "wb") as file:
                    file.write(file_bytes)

                documents = load_pdf(file_path)

                if documents:

                    st.session_state.all_documents.extend(documents)

                    st.session_state.processed_files.append(file_name)

            if st.session_state.all_documents:

                chunks = split_documents(
                    st.session_state.all_documents
                )

                st.session_state.vector_store = create_vector_store(chunks)

            st.session_state.documents_loaded = True

    except Exception as e:

        st.error(f"Error loading saved PDFs: {e}")


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("📚 RAG AI Assistant")

    st.caption("Your intelligent PDF research companion")

    st.divider()

    st.subheader("🎨 Appearance")

    theme_choice = st.radio(
        "Choose Theme",
        ["🌙 Dark", "☀️ Light"],
        index=0 if st.session_state.theme == "dark" else 1
    )

    selected_theme = (
        "dark" if theme_choice == "🌙 Dark" else "light"
    )

    if selected_theme != st.session_state.theme:
        st.session_state.theme = selected_theme
        st.rerun()

    st.divider()

    st.subheader("📂 Processed Documents")

    if st.session_state.processed_files:

        for file_name in st.session_state.processed_files:

            st.write("📄", file_name)

            if st.button(
                f"Remove {file_name}",
                key=f"remove_{file_name}"
            ):
                delete_pdf(file_name)

                st.session_state.processed_files.remove(file_name)

                st.session_state.all_documents = [
                    doc for doc in st.session_state.all_documents
                    if doc["metadata"]["source"] != file_name
                ]

                if st.session_state.all_documents:

                    st.session_state.vector_store = rebuild_vector_store(
                        st.session_state.all_documents
                    )

                else:

                    st.session_state.vector_store = None

                st.session_state.chat_history = []

                st.rerun()

    else:

        st.caption("No documents uploaded yet.")

    st.divider()

    if st.button("🗑️ Clear Chat History", use_container_width=True):

        st.session_state.chat_history = []
        st.rerun()


# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="main-title">📚 RAG AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload your PDFs and ask questions using AI.</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- PDF UPLOAD ----------------

st.subheader("📄 Upload PDF Documents")

uploaded_files = st.file_uploader(
    "Choose one or multiple PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("⚡ Process PDFs", use_container_width=True):

    if not uploaded_files:

        st.warning("Please upload at least one PDF.")

    else:

        try:

            os.makedirs("data/uploaded_pdfs", exist_ok=True)

            with st.spinner("Processing your PDF documents..."):

                existing_names = set(st.session_state.processed_files)

                for uploaded_file in uploaded_files:

                    file_name = uploaded_file.name

                    if file_name in existing_names:
                        continue

                    file_path = os.path.join(
                        "data",
                        "uploaded_pdfs",
                        file_name
                    )

                    with open(file_path, "wb") as file:
                        file.write(uploaded_file.getbuffer())
                    upload_pdf(file_name, uploaded_file.getvalue())

                    documents = load_pdf(file_path)

                    if documents:

                        st.session_state.all_documents.extend(documents)

                        st.session_state.processed_files.append(file_name)

                        existing_names.add(file_name)

                if not st.session_state.all_documents:

                    st.error("No readable text found in the uploaded PDFs.")

                else:

                    chunks = split_documents(
                        st.session_state.all_documents
                    )

                    st.session_state.vector_store = create_vector_store(chunks)

                    st.session_state.chat_history = []

                    st.success("PDF documents processed successfully!")

                    st.write(
                        f"Total PDFs: {len(st.session_state.processed_files)}"
                    )

                    st.write(
                        f"Total Pages: {len(st.session_state.all_documents)}"
                    )

                    st.write(
                        f"Total Text Chunks: {len(chunks)}"
                    )

        except Exception as e:

            st.error(f"Error processing PDFs: {e}")


st.divider()


# ---------------- CHAT SECTION ----------------

st.subheader("💬 Chat with Your Documents")

st.caption("Ask questions based on your uploaded PDF documents.")

for chat in st.session_state.chat_history:

    with st.chat_message("user"):
        st.write(chat["question"])

    with st.chat_message("assistant"):

        st.write(chat["answer"])

        if chat["sources"]:

            with st.expander("📚 View Sources"):

                for source in chat["sources"]:

                    st.write(
                        f"📄 {source['source']} | Page {source['page']}"
                    )


question = st.chat_input(
    "Ask something about your PDFs..."
)

if question:

    if st.session_state.vector_store is None:

        st.warning("Please upload and process PDFs first.")

    else:

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

                try:

                    answer, sources = get_rag_answer(
                        st.session_state.vector_store,
                        question
                    )

                    st.write(answer)

                    if sources:

                        with st.expander("📚 View Sources"):

                            for source in sources:

                                st.write(
                                    f"📄 {source['source']} | Page {source['page']}"
                                )

                    st.session_state.chat_history.append({
                        "question": question,
                        "answer": answer,
                        "sources": sources
                    })

                except Exception as e:

                    st.error(f"Error: {e}")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Built with Python • Streamlit • Gemini AI • FAISS"
)
