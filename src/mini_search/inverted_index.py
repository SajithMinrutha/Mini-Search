from document import Document
from text_processor import TextProcessor


class InvertedIndex:
    def __init__(self):
        self.doc_list = []
        self.index = {}
        self.add_document()
        self.add_index()

    def add_document(self):
        for i in range(1, 3):
            with open(
                f"/Users/sajithminrutha/Documents/python/Projects/Mini Search/src/mini_search/documents/document{i}.txt",
                "r",
            ) as f:
                self.doc_list.append(Document(i, f.read()))

    def add_index(self):
        for doc_id, doc in enumerate(self.doc_list, start=1):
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
