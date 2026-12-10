"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.
"""

#test cases for response functions highlighting normal and boundary cases
import pytest
from core.response import generate_response
from core.index import BM25Index
from core.text import Chunk

from core.index import BM25Index
from core.response import generate_response
from core.text import Chunk

def build(texts):
    index = BM25Index()
    index.build_index([Chunk(id=i, text=t, doc_name="doc", position=i) for i, t in enumerate(texts)])
    return index

TEXTS = [
    "Mitochondria produce energy. They are found in cells.",
    "Plants use photosynthesis to make glucose. Leaves are green.",
]

# Normal
def test_best_sentence_first_with_source():
    index = build(TEXTS)
    query = "photosynthesis glucose"
    result = generate_response(query, index.search(query), index, n=2)
    sentence, chunk = result[0]
    assert sentence == "Plants use photosynthesis to make glucose."
    assert chunk.text == TEXTS[1]

# Boundary
def test_no_matching_sentence_returns_empty():
    index = build(TEXTS)
    query = "volcano"
    assert generate_response(query, index.search(query), index) == []

