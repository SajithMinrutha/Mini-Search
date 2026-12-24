from .inverted_index import InvertedIndex
from .text_processor import TextProcessor


class SearchEngine:
    def __init__(self, documents):
        self.inverted_index = InvertedIndex(documents)

    def search(self, query):
        results = []
        tokens = TextProcessor.process(query)
        for term in tokens:
            info = self.inverted_index.get_term_stats(term)
            if info is not None:
                results.append(info)
        return results
