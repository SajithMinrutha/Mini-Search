from mini_search.document_loader import load_documents
from mini_search.search_engine import SearchEngine


def test_searching_loaded_text_files(tmp_path):
    (tmp_path / "01_python.txt").write_text(
        "Python is useful for machine learning.",
        encoding="utf-8",
    )
    (tmp_path / "02_ml.txt").write_text(
        "Machine learning improves machine learning search.",
        encoding="utf-8",
    )
    documents = load_documents(tmp_path)
    engine = SearchEngine(documents)
    results = engine.ranked_search("machine learning")
    assert [result["doc_id"] for result in results] == [2, 1]
    assert results[0]["score"] > results[1]["score"]
    assert results[0]["matched_terms"] == ["machine", "learning"]
