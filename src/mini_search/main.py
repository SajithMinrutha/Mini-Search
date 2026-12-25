from .document_loader import load_documents
from .search_engine import SearchEngine


def main():
    documents = load_documents(
        "/Users/sajithminrutha/Documents/python/Projects/Mini Search/src/mini_search/documents"
    )
    search_engine = SearchEngine(documents)
    search_result = search_engine.search(
        "Deep learning has transformed artificial intelligence"
    )
    ranked_search_result = search_engine.ranked_search(
        "Deep learning has transformed artificial intelligence"
    )
    print("normal results")
    for result in search_result:
        print(result)
    print("ranked results")
    for result in ranked_search_result:
        print(result)


if __name__ == "__main__":
    main()
