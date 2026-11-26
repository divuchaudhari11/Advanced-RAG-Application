from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store

# Load PDF
pdf_path = "data/uploaded_pdfs/sample.pdf"

documents = load_pdf(pdf_path)

# Create Chunks
chunks = split_documents(documents)

# Create FAISS Vector Store
vector_store = create_vector_store(chunks)

print("FAISS Vector Database Created Successfully!")

# Search Test
query = "What is Artificial Intelligence?"

results = vector_store.similarity_search(
    query,
    k=3
)

print("\nSearch Results:")

for i, result in enumerate(results, start=1):

    print("\nResult:", i)
    print("Page:", result.metadata["page"])
    print("Content:", result.page_content[:200])