"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.
"""

#tests for the storage.py file highlighting normal, invalid and boundary cases

import pytest
from core.library import Library
from core.storage import save_library, load_library

#normal case: test saving and loading a library with documents
def test_save_then_load_gives_same_results(tmp_path):
    doc = tmp_path / "biology.txt"
    doc.write_text("Photosynthesis makes glucose. Mitochondria produce energy.", encoding="utf-8")
    library = Library()
    library.add_document(str(doc))

    save_path = str(tmp_path / "library.json")
    save_library(library, save_path)
    loaded = load_library(save_path)

    query = "photosynthesis glucose"
    assert loaded.list_documents() == library.list_documents()
    assert loaded.search(query, "biology.txt") == library.search(query, "biology.txt")

#boundary case
def test_missing_file_gives_empty_library(tmp_path):
    loaded = load_library(str(tmp_path / "does_not_exist.json"))
    assert isinstance(loaded, Library)
    assert loaded.documents == {}

#Invalid: malformed JSON is rejected and moved to a backup instead of being overwritten
def test_corrupted_json(tmp_path):
    path = tmp_path / "library.json"
    path.write_text("{malformed_json: true,}", encoding="utf-8")
    with pytest.raises(ValueError, match="Saved library is corrupted"):
        load_library(str(path))
    assert not path.exists()
    assert (tmp_path / "library.json.bak").read_text(encoding="utf-8") == "{malformed_json: true,}"

#Invalid: valid JSON with the wrong structure is treated as corrupted, not a crash
def test_wrong_structure_json(tmp_path):
    path = tmp_path / "library.json"
    path.write_text('{"a.txt": [{"bad": 1}]}', encoding="utf-8")
    with pytest.raises(ValueError, match="Saved library is corrupted"):
        load_library(str(path))
    assert (tmp_path / "library.json.bak").exists()