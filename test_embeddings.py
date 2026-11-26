from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.embeddings import get_embeddings

# Load PDF
pdf_path = "data/uploaded_pdfs/sample.pdf"

documents = load_pdf(pdf_path)

# Create Chunks
chunks = split_documents(documents)

# Initialize Embeddings
embeddings = get_embeddings()

# Convert first chunk into vector
vector = embeddings.embed_query(
    chunks[0]["page_content"]
)

print("Gemini Embeddings Successfully Created!")
print("Total Chunks:", len(chunks))
print("Vector Dimensions:", len(vector))
print("First 5 Vector Values:", vector[:5])