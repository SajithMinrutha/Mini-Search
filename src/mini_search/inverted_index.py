from .text_processor import TextProcessor


class InvertedIndex:
    """create inverted index data structure to store all the terms in documents"""

    def __init__(self, documents=None):
        self.doc_list = []
        self.index = {}
        if documents is not None:
            for document in documents:
                self.add_index(document)

    def add_index(self, document):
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
