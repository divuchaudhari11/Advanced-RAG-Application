from src.pdf_loader import load_pdf
from src.text_splitter import split_documents

pdf_path = "data/uploaded_pdfs/sample.pdf"

documents = load_pdf(pdf_path)

chunks = split_documents(documents)

print("Text Splitting Successfully!")
print("Total Pages:", len(documents))
print("Total Chunks:", len(chunks))

for i, chunk in enumerate(chunks[:5], start=1):

    print("\nChunk:", i)
    print("Page:", chunk["metadata"]["page"])
    print("Text:", chunk["page_content"][:200])