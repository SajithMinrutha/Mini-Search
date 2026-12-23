import pytest

from mini_search.text_processor import TextProcessor


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Hello, World!", ["hello", "world"]),
        ("Hello   World", ["hello", "world"]),
        ("It's a test!", ["its", "a", "test"]),
        ("Price: $100", ["price", "100"]),
        ("", []),
        ("Hello", ["hello"]),
    ],
)
def test_text_processor(text, expected):
    assert TextProcessor.process(text) == expected
