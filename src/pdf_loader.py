from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path):
    """
    Read PDF and extract text page by page.
    """

    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            documents.append({
                "page_content": text,
                "metadata": {
                    "source": Path(file_path).name,
                    "page": page_number
                }
            })

    return documents