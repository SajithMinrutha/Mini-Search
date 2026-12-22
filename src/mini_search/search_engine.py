from text_processor import TextProcessor


class SearchEngine:
    def __init__(self, inverted_index):
        self.inverted_index = inverted_index
        self.results = []

    def search(self, query):
        tokens = TextProcessor.process(query)
        for term in tokens:
            info = self.inverted_index.get_term_stats(term)
            self.results.append(info)
        return self.results
