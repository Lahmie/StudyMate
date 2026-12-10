"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.
"""

#tests for the library.py file for normal, invalid and boundary cases
import pytest
from core.library import Library


def write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return str(path)

# Normal
def test_add_then_search(tmp_path):
    library = Library()
    name = library.add_document(write(tmp_path, "biology.txt", "Photosynthesis makes glucose in plants."))
    results = library.search("photosynthesis", name)
    assert name == "biology.txt"
    assert "Photosynthesis" in results[0][0].text

# Boundary
def test_two_documents_dont_mix(tmp_path):
    library = Library()
    library.add_document(write(tmp_path, "biology.txt", "Photosynthesis makes glucose in plants."))
    library.add_document(write(tmp_path, "history.txt", "Napoleon became emperor in 1804."))
    assert library.search("Napoleon", "biology.txt") == []
    assert library.search("photosynthesis", "history.txt") == []

# Invalid
def test_duplicate_add(tmp_path):
    library = Library()
    path = write(tmp_path, "biology.txt", "Photosynthesis makes glucose in plants.")
    library.add_document(path)
    with pytest.raises(ValueError, match="already exists"):
        library.add_document(path)

def test_remove_unknown_name():
    with pytest.raises(KeyError, match="No document found"):
        Library().remove_document("missing.txt")

