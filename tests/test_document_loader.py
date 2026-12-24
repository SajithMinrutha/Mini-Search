import pytest

from mini_search.document_loader import load_documents


@pytest.fixture
def documents_directory(tmp_path):
    (tmp_path / "document1.txt").write_text(
        "Python is a programming language.",
        encoding="utf-8",
    )
    (tmp_path / "document2.txt").write_text(
        "Machine learning uses data.",
        encoding="utf-8",
    )
    (tmp_path / "document3.txt").write_text(
        "Deep learning uses neural networks.",
        encoding="utf-8",
    )
    return tmp_path


def test_load_documents(documents_directory):
    documents = load_documents(documents_directory)
    assert len(documents) == 3
    assert [doc.id for doc in documents] == [1, 2, 3]
    assert documents[0].get_content() == "Python is a programming language."
    assert documents[1].get_content() == "Machine learning uses data."
    assert documents[2].get_content() == "Deep learning uses neural networks."
