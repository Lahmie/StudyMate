# Test cases for text processing functions
import pytest
from core.text import create_chunks, tokenize
def test_normalize_text():
    text = "The school is resuming tomorrow."
    expected_output = ["school", "resuming", "tomorrow"]

    assert tokenize(text) == expected_output

def test_empty_string():
    text = ""
    expected_output = []
    assert tokenize(text) == expected_output

def test_overlap_is_greater_than_chunk_size():
    text = "This is a test string to check the behavior when overlap is greater than chunk size."
    doc_name = "test_doc"
    chunk_size = 10
    overlap = 15  # Overlap greater than chunk size

    with pytest.raises(ValueError) as excinfo:
        create_chunks(text, doc_name, chunk_size, overlap)
    assert "overlap must be less than chunk_size" in str(excinfo.value)