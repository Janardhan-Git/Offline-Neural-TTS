import textract
from docx import Document
from pypdf import PdfReader

def load_text(file):
    name = file.name.lower()

    if name.endswith(".txt") or name.endswith(".md"):
        return file.read().decode("utf-8")

    if name.endswith(".docx"):
        doc = Document(file)
        return "\n".join(p.text for p in doc.paragraphs)

    if name.endswith(".doc"):
        return textract.process(file).decode("utf-8")

    if name.endswith(".pdf"):
        reader = PdfReader(file)
        return "\n".join(p.extract_text() or "" for p in reader.pages)

    raise ValueError("Unsupported file type")
