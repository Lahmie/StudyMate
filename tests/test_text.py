"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.
"""

# Test cases for text processing functions highlighting normal, invalid, and boundary cases
import pytest
from core.text import create_chunks, tokenize

#normal case: test the tokenize function with a simple sentence
def test_tokenize_punctuation_and_stopwords():
    text = "This is a test document, which contains punctuation like commas, periods, and exclamation marks!"
    expected_tokens = ['test', 'document', 'contains','punctuation', 'commas', 'periods', 'exclamation', 'marks']
    assert tokenize(text) == expected_tokens

#boundary case: test the tokenize function with an empty string, and test the create_chunks function with exactly chunk_size words
def test_tokenize_empty_string():
    text = ""
    expected_tokens = []
    assert tokenize(text) == expected_tokens

def test_exactly_chunk_size_words():
    text = "word " * 80  # 80 words, each 'word' is 4 characters
    doc_name = "test_doc"
    chunks = create_chunks(text.strip(), doc_name, chunk_size=80, overlap=20)
    assert len(chunks) == 1
    assert chunks[0].text == text.strip()

#invalid case: test the create_chunks function with invalid chunk_size and overlap values
def test_invalid_chunk_size():
    text = "This is a test string."
    doc_name = "test_doc"
    chunk_size = 0
    overlap = 10

    with pytest.raises(ValueError) as excinfo:
        create_chunks(text, doc_name, chunk_size, overlap)
    assert "chunk_size must be a positive integer" in str(excinfo.value)

def test_invalid_overlap():
    text = "This is a test string."
    doc_name = "test_doc"
    chunk_size = 10
    overlap = -5

    with pytest.raises(ValueError) as excinfo:
        create_chunks(text, doc_name, chunk_size, overlap)
    assert "overlap must be a non-negative integer" in str(excinfo.value)