from inverted_index import InvertedIndex
from ranker import Ranker
from search_engine import SearchEngine


def main():
    inverted_index = InvertedIndex()
    search_engine = SearchEngine(inverted_index)
    print(search_engine.search("deep learning"))
    ranker = Ranker(inverted_index)
    term_frequency = ranker.calculate_tf("deep", 1)
    document_frequency = ranker.calculate_df("deep")
    inverse_document_frequency = ranker.calculate_idf("deep")
    print(term_frequency)
    print(document_frequency)
    print(inverse_document_frequency)
    print(ranker.calculate_score("deep learning", 1))
    print(ranker.ranked_results("python"))


if __name__ == "__main__":
    main()
