import pytest

from mini_search.document import Document
from mini_search.search_engine import SearchEngine


@pytest.fixture
def search_engine():
    documents = [
        Document(1, "Python is great Python"),
        Document(2, "Python is powerful"),
        Document(3, "Machine learning is great"),
    ]
    search_engine = SearchEngine(documents)
    return search_engine


def test_search(search_engine):
    assert len(search_engine.search("python")) == 2
    assert len(search_engine.search("python machine")) == 3
    assert search_engine.search("javascript") == []
    assert search_engine.search("") == []


def test_ranked_search(search_engine):
    normal_results = search_engine.search("great python")
    ranked_results = search_engine.ranked_search("great python")
    assert [result["doc_id"] for result in normal_results] == [1, 3, 2]
    assert [result["doc_id"] for result in ranked_results] == [1, 2, 3]
    assert ranked_results != normal_results
    assert all("score" in result for result in ranked_results)
    assert ranked_results[0]["score"] > ranked_results[1]["score"]
