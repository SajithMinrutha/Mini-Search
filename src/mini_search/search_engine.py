from .inverted_index import InvertedIndex
from .ranker import Ranker
from .text_processor import TextProcessor


class SearchEngine:
    def __init__(self, documents):
        self.documents = {doc.id: doc for doc in documents}
        self.inverted_index = InvertedIndex(documents)

    def search(self, query):
        results = {}
        tokens = list(dict.fromkeys(TextProcessor.process(query)))
        for term in tokens:
            info = self.inverted_index.get_term_stats(term)
            if info is None:
                continue
            for doc_id in info["documents"]:
                if doc_id not in results:
                    results[doc_id] = {
                        "doc_id": doc_id,
                        "matched_terms": [],
                    }
                results[doc_id]["matched_terms"].append(term)
        return list(results.values())

    def ranked_search(self, query):
        ranker = Ranker(self.inverted_index)
        ranked_docs = ranker.ranked_results(query)
        tokens = list(dict.fromkeys(TextProcessor.process(query)))

        results = []
        for doc_id, score in ranked_docs:
            matched_terms = [
                term
                for term in tokens
                if (term_stats := self.inverted_index.get_term_stats(term)) is not None
                and doc_id in term_stats["documents"]
            ]
            results.append(
                {
                    "doc_id": doc_id,
                    "score": score,
                    "matched_terms": matched_terms,
                }
            )

        return results
