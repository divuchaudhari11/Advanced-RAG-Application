
from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store
from src.rag_pipeline import get_rag_answer

# Load PDF
pdf_path = "data/uploaded_pdfs/sample.pdf"

documents = load_pdf(pdf_path)

# Split Text
chunks = split_documents(documents)

# Create Vector Database
vector_store = create_vector_store(chunks)

# Ask Question
question = "What is Artificial Intelligence?"

answer, sources = get_rag_answer(
    vector_store,
    question
)

print("\n========== RAG ANSWER ==========")
print(answer)

print("\n========== SOURCES ==========")

for source in sources:
    print(
        "File:", source["source"],
        "| Page:", source["page"]
    )
