from document import Document
from text_processor import TextProcessor


class InvertedIndex:
    def __init__(self, documents: list[Document] | None = None):
        self.doc_list = []
        self.index = {}

        if documents is not None:
            for document in documents:
                self.add_document(document)

    def add_document(self, document):
        self.doc_list.append(document)
        tokens = TextProcessor.process(document.get_content())
        for term in tokens:
            if term not in self.index:
                self.index[term] = {}
            if document.id not in self.index[term]:
                self.index[term][document.id] = 0
            self.index[term][document.id] += 1

    def get_term_stats(self, term):
        if term not in self.index:
            return None
        return {
            "term": term,
            "document_frequency": len(self.index[term]),
            "total_frequency": sum(self.index[term].values()),
            "documents": self.index[term],
        }

    def size(self):
        return len(self.index)
