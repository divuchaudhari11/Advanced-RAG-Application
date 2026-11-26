from src.pdf_loader import load_pdf

pdf_path = "data/uploaded_pdfs/sample.pdf"

documents = load_pdf(pdf_path)

print("PDF Loaded Successfully!")
print("Total Pages:", len(documents))

for doc in documents[:2]:
    print("\nPage:", doc["metadata"]["page"])
    print(doc["page_content"][:300])