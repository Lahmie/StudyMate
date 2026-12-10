"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.
"""

#tests to test the index.py file for normal, invalid and boundary cases
import pytest
from core.index import BM25Index
from core.library import Library
from core.text import Chunk

def build(texts):
    index = BM25Index()
    index.build_index([Chunk(id=i, text=t, doc_name="doc", position=i) for i, t in enumerate(texts, start=1)])
    return index

TEXTS = [
    "Cats chase mice around the barn.",      # C1
    "Dogs like to chase cats.",               # C2
    "The French revolution began in 1789.",   # C3
]

# Normal
def test_cats_mice_ranks_c1_first():
    results = build(TEXTS).search("cats mice")
    assert results[0][0].id == 1

# Boundary
def test_top_k_larger_than_matches():
    results = build(TEXTS).search("cats", top_k=10)
    assert len(results) == 2   # only C1 and C2 mention cats

def test_query_of_only_stopwords():
    assert build(TEXTS).search("the and of is") == []

# Invalid
def test_top_k_zero():
    with pytest.raises(ValueError, match="top_k must be at least 1"):
        build(TEXTS).search("cats", top_k=0)