import pytest

from mini_search.document import Document
from mini_search.inverted_index import InvertedIndex
from mini_search.search_engine import SearchEngine


@pytest.fixture
def search_engine():
    documents = [
        Document(1, "Python is great Python"),
        Document(2, "Python is powerful"),
        Document(3, "Machine learning is great"),
    ]

    index = InvertedIndex(documents)
    return SearchEngine(index)


def test_search(search_engine):
    assert len(search_engine.search("python")) == 1
    assert len(search_engine.search("python machine")) == 2
    assert search_engine.search("javascript") == []
    assert search_engine.search("") == []
