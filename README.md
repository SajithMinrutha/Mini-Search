# Mini-Search

A lightweight python search engine for txt files

Mini search loads text files from a directory,builds an inverted index,and return matching documents.It also supports TF-IDF ranking to place more relevant results first

## Features

-Loads `.txt` files from a directory\
-Normalize and tokenizes text\
-Builds an inverted index\
-Supports keyword search\
-Supports TF-IDF ranked search\
-Returns matched terms and ranking results when ranked search is used\
-Includes unit and integration tests

### Install from github

```bash
pip install git+https://github.com/SajithMinrutha/mini-search.git
```

### Install from a local clone

```bash
git clone https://github.com/SajithMinrutha/mini-search.git
cd mini-search
pip install .
```

## Usage

Create a folder containing `.txt` files:

```text
my-project/
├── app.py
└── documents/
    ├── python.txt
    └── machine_learning.txt
```

Then use the package in `app.py`:

```python
from mini_search import SearchEngine,load_documents

documents = load_documents("./documents")
engine = SearchEngine(documents)
results=engine.search("machine learning")

for result in results:
    print(result)
```

### Ranked search

```python
from mini_search import SearchEngine, load_documents

documents = load_documents("./documents")
engine = SearchEngine(documents)

results = engine.ranked_search("machine learning")

for result in results:
    print(result)
```

Example result:

```python
{
    "doc_id": 2,
    "score": 2.81,
    "matched_terms": ["machine", "learning"],
}
```

### How it works

```text
.txt files
    ↓
load_documents()
    ↓
TextProcessor
    ↓
InvertedIndex
    ↓
SearchEngine
    ↓
TF-IDF ranked results
```

- `TextProcessor` normalizes text and splits it into terms.
- `InvertedIndex` maps each term to the documents containing it.
- `Ranker` calculates TF-IDF relevance scores.
- `SearchEngine` provides normal and ranked search methods.

## Running tests

```bash
uv run pytest -q
```

## Project structure

```text
src/mini_search/
├── document.py
├── document_loader.py
├── text_processor.py
├── inverted_index.py
├── ranker.py
└── search_engine.py

tests/
├── test_document_loader.py
├── test_text_processor.py
├── test_inverted_index.py
├── test_ranker.py
├── test_search_engine.py
└── test_integration.py
```

## Future improvements

- PDF, HTML, and DOCX document support
- Phrase search
- Stop-word removal and stemming
- Persistent index storage
- Search-result snippets
- Filtering by document metadata
