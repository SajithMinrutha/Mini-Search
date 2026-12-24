import pytest

from mini_search.document import Document
from mini_search.inverted_index import InvertedIndex


@pytest.fixture
def inverted_index():
    documents = [
        Document(1, "Python is great Python"),
        Document(2, "Python is powerful"),
        Document(3, "Machine learning is great"),
    ]
    inverted_index = InvertedIndex(documents)
    return inverted_index


def test_add_index(inverted_index):
    assert inverted_index.index["python"] == {1: 2, 2: 1}


def test_get_term_stats(inverted_index):
    assert inverted_index.get_term_stats("great") == {
        "term": "great",
        "document_frequency": 2,
        "total_frequency": 2,
        "documents": {1: 1, 3: 1},
    }


def test_size(inverted_index):
    assert inverted_index.size() == 6
