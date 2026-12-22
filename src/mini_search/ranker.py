import math

from text_processor import TextProcessor


class Ranker:
    def __init__(self, inverted_index):
        self.inverted_index = inverted_index

    def calculate_tf(self, term, doc_id):
        content = self.inverted_index.get_term_stats(term)
        if content is None:
            return 0
        return content["documents"].get(doc_id, 0)

    def calculate_df(self, term):
        content = self.inverted_index.get_term_stats(term)
        if content is None:
            return 0
        return content["document_frequency"]

    def calculate_idf(self, term):
        total_docs = len(self.inverted_index.doc_list)
        df = self.calculate_df(term)
        idf = math.log((total_docs + 1) / (df + 1)) + 1
        return idf

    def calculate_tfidf(self, term, doc_id):
        tf = self.calculate_tf(term, doc_id)
        idf = self.calculate_idf(term)
        return tf * idf

    def calculate_score(self, query, doc_id):
        tokens = TextProcessor.process(query)
        total_score = 0
        for token in tokens:
            total_score += self.calculate_tfidf(token, doc_id)
        return total_score

    def ranked_results(self, query):
        tokens = TextProcessor.process(query)
        scores = {}
        for doc in self.inverted_index.doc_list:
            score = self.calculate_score(query, doc.id)
            if score > 0:
                scores[doc.id] = score
        ranked_docs = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return ranked_docs
