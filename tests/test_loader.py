#test functions for uploading a document
from core.loader import load_document

def test_load_document_txt():
    file_path = "tests/test_data/sample.txt"
    file_name, content = load_document(file_path)
    assert file_name == "sample.txt"
    assert content.strip() == "This is a sample text file for testing."


def test_missing_file_path():
    try:
        load_document("")
    except FileNotFoundError as e:
        assert str(e) == "No file path provided."    