from .document_loader import load_documents
from .search_engine import SearchEngine


def main():
    documents = load_documents(
        "/Users/sajithminrutha/Documents/python/Projects/Mini Search/src/mini_search/documents"
    )
    search_engine = SearchEngine(documents)
    search_engine.search("Python is great")


if __name__ == "__main__":
    main()
