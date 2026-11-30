#Search using inverted index + bm25 ranking, top-k reuslts using heapq
from collections import Counter

from core.text import Chunk, tokenize

class Indexing:
    def __init__(self):
        self.chunks = {} # chunk_id -> Chunk object
        self.postings = {}  # Inverted index: term -> list of (chunk_id, term_count)
        self.doc_lengths = {}  # Document lengths for BM25 scoring
        self.avg_doc_length = 0  # Average document length for BM25 scoring

    def build_index(self, chunks):
        """
        Builds the inverted index and calculates document lengths for BM25 scoring.
        
        Args:
            chunks (list): A list of Chunk objects to be indexed.
        """

        #store chunks and calculate document lengths
        for chunk in chunks:
            self.chunks[chunk.id] = chunk
            tokens = tokenize(chunk.text)
            self.doc_lengths[chunk.id] = len(tokens)
            term_counts = Counter(tokens)
            for term, count in term_counts.items():
                if term not in self.postings:
                    self.postings[term] = []
                self.postings[term].append((chunk.id, count))

        #calculate average document length
        total_length = sum(self.doc_lengths.values())
        self.avg_doc_length = total_length / len(self.doc_lengths) if self.doc_lengths else 0

        return self.postings, self.doc_lengths, self.avg_doc_length


search = Indexing()
print(search.build_index([Chunk(id=1, text="Hello, world!", doc_name="doc1", position=0), Chunk(id=2, text="Another chunk of hello world text.", doc_name="doc2", position=0)]))