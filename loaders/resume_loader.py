from pypdf import PdfReader
from langchain_core.documents import Document


def load_resume(file_path):
    """
    Load a PDF resume and convert each page
    into a LangChain Document.
    """

    print(f"Loading resume: {file_path}")

    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:
            document = Document(
                page_content=text,
                metadata={
                    "source": file_path,
                    "page": page_number
                }
            )

            documents.append(document)

    print(f"Total pages: {len(documents)}")

    return documents