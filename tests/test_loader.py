"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.
"""

#test cases for loader functions highlighting normal, invalid, and boundary cases
import pytest
from core.loader import load_document

import pytest
from core.loader import load_document

# Normal
def test_load_text_file(tmp_path):
    text = "Photosynthesis turns sunlight into glucose. " * 20 
    path = tmp_path / "notes.txt"
    path.write_text(text, encoding="utf-8")
    name, content = load_document(str(path))
    assert name == "notes.txt"
    assert content == text.strip()

# Boundary
def test_whitespace_only_file(tmp_path):
    path = tmp_path / "blank.txt"
    path.write_text("   \n\t  \n", encoding="utf-8")
    with pytest.raises(ValueError, match="empty or contains no extractable text"):
        load_document(str(path))

# Invalid
def test_unsupported_docx(tmp_path):
    path = tmp_path / "notes.docx"
    path.write_text("some content", encoding="utf-8")
    with pytest.raises(ValueError, match="not supported"):
        load_document(str(path))

def test_missing_path():
    with pytest.raises(FileNotFoundError, match="No file path provided."):
        load_document("")