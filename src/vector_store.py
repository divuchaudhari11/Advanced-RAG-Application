
from langchain_community.vectorstores import FAISS
from src.embeddings import get_embeddings
from src.text_splitter import split_documents


def create_vector_store(chunks):

    if not chunks:
        return None

    embeddings = get_embeddings()

    texts = [
        chunk["page_content"]
        for chunk in chunks
    ]

    metadatas = [
        chunk["metadata"]
        for chunk in chunks
    ]

    vector_store = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas
    )

    return vector_store


def rebuild_vector_store(all_documents):

    if not all_documents:
        return None

    chunks = split_documents(all_documents)

    vector_store = create_vector_store(chunks)

    return vector_store
