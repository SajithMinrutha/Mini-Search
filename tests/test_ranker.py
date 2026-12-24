import math

import pytest

from mini_search.document import Document
from mini_search.inverted_index import InvertedIndex
from mini_search.ranker import Ranker


@pytest.fixture
def ranker():
    documents = [
        Document(1, "Python is great Python"),
        Document(2, "Python is powerful"),
        Document(3, "Machine learning is great"),
    ]
    index = InvertedIndex(documents)
    return Ranker(index)


def test_calculate_tf(ranker):
    assert ranker.calculate_tf("python", 1) == 2
    assert ranker.calculate_tf("python", 2) == 1
    assert ranker.calculate_tf("machine", 1) == 0
    assert ranker.calculate_tf("unknown", 1) == 0


def test_calculate_df(ranker):
    assert ranker.calculate_df("python") == 2
    assert ranker.calculate_df("great") == 2
    assert ranker.calculate_df("machine") == 1
    assert ranker.calculate_df("unknown") == 0


def test_calculate_idf(ranker):
    expected_idf = math.log((3 + 1) / (2 + 1)) + 1
    assert ranker.calculate_idf("great") == pytest.approx(expected_idf)


def test_calculate_tfidf(ranker):
    expected_idf = math.log((3 + 1) / (1 + 1)) + 1
    assert ranker.calculate_tfidf("learning", 3) == pytest.approx(expected_idf)


def test_calculate_score(ranker):
    expected = (
        ranker.calculate_tfidf("python", 2)
        + ranker.calculate_tfidf("is", 2)
        + ranker.calculate_tfidf("powerful", 2)
    )
    assert ranker.calculate_score(["python", "is", "powerful"], 2) == pytest.approx(
        expected
    )

    repeated_expected = 2 * ranker.calculate_tfidf("python", 1)
    assert ranker.calculate_score(["python", "python"], 1) == pytest.approx(
        repeated_expected
    )
    assert ranker.calculate_score([], 1) == 0


def test_ranked_results(ranker):
    results = ranker.ranked_results("python")
    assert results[0][0] == 1
    assert results[1][0] == 2
    assert ranker.ranked_results("") == []
    assert ranker.ranked_results("javascript") == []
