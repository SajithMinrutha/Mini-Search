from pathlib import Path

from document import Document
from text_processor import TextProcessor


class InvertedIndex:
    def __init__(self):
        self.doc_list = []
        self.index = {}
        self.add_document()
        self.add_index()

    def add_document(self):
        p = Path(
            "/Users/sajithminrutha/Documents/python/Projects/Mini Search/src/mini_search/documents"
        )
        file_list = [x.name for x in p.iterdir() if x.is_file() and x.suffix == ".txt"]
        for i, file in enumerate(file_list, start=1):
            print(file)
            with open(
                f"/Users/sajithminrutha/Documents/python/Projects/Mini Search/src/mini_search/documents/{file}",
                "r",
            ) as f:
                self.doc_list.append(Document(i, f.read()))

    def add_index(self):
        for doc in self.doc_list:
            doc_id = doc.id
            tokens = TextProcessor.process(doc.get_content())
            for term in tokens:
                if term not in self.index:
                    self.index[term] = {}
                if doc_id not in self.index[term]:
                    self.index[term][doc_id] = 0
                self.index[term][doc_id] += 1

    def get_term_stats(self, term):
        if term not in self.index:
            return None
        else:
            return {
                "term": term,
                "document_frequency": len(self.index[term]),
                "total_frequency": sum(self.index[term].values()),
                "documents": self.index[term],
            }

    def size(self):
        return len(self.index)
