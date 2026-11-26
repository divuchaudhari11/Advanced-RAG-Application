from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        length_function=len
    )

    chunks = []

    for doc in documents:

        split_texts = splitter.split_text(
            doc["page_content"]
        )

        for text in split_texts:

            chunks.append({
                "page_content": text,
                "metadata": doc["metadata"]
            })

    return chunks