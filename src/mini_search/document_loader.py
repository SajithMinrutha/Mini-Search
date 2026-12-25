from pathlib import Path

from .document import Document


def load_documents(directory):
    """inject documents into the inverted index class"""
    dir = Path(directory)
    documents = []
    file_list = sorted(x for x in dir.iterdir() if x.is_file() and x.suffix == ".txt")
    for i, file in enumerate(file_list, start=1):
        content = file.read_text(encoding="utf-8")
        documents.append(Document(i, content))
    return documents
