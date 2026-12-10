"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.

GPT-4 was used to improve the docstrings for the functions in this file.
"""

from collections import Counter
from core.text import Chunk, tokenize
import math
import heapq

class BM25Index:
    def __init__(self):
        self.chunks = {} # chunk_id -> Chunk object
        self.postings = {}  # Inverted index: term -> list of (chunk_id, term_count)
        self.doc_lengths = {}  # Document lengths for BM25 scoring
        self.avg_doc_length = 0  # Average document length for BM25 scoring
        self.k1 = 1.5  # BM25 parameter
        self.b = 0.75  # BM25 parameter

    def build_index(self, chunks):
        """
        Builds the inverted index and calculates document lengths for BM25 scoring.
        
        Args:
            chunks (list): A list of Chunk objects to be indexed.
        """
        self.chunks = {}
        self.postings = {}
        self.doc_lengths = {}
        self.avg_doc_length = 0
        
        
        for chunk in chunks:
            self.chunks[chunk.id] = chunk
            tokens = tokenize(chunk.text)
            self.doc_lengths[chunk.id] = len(tokens)
            term_counts = Counter(tokens)
            for term, count in term_counts.items():
                if term not in self.postings:
                    self.postings[term] = {}
                self.postings[term][chunk.id] = count

        #calculate average document length
        total_length = sum(self.doc_lengths.values())
        self.avg_doc_length = total_length / len(self.doc_lengths) if self.doc_lengths else 0

        return self.postings, self.doc_lengths, self.avg_doc_length

    #Helper function for Inverse document frequency (IDF) calculation for BM25 scoring
    def idf(self, term):
        n_docs = len(self.chunks)
        n_docs_with_term = len(self.postings.get(term, {}))
        return math.log((n_docs - n_docs_with_term + 0.5) / (n_docs_with_term + 0.5) + 1) if n_docs_with_term > 0 else 0

    def bm25_score(self, query):
        """
        Calculates BM25 scores for the given query against the indexed chunks.
        
        Args:
            query (str): The search query.        

        Returns:
            dict[int, float]: A dictionary mapping chunk IDs to their BM25 scores.
        """
        query_terms = set(tokenize(query))
        scores = {}
        for term in query_terms:
            if term in self.postings:
                idf_score = self.idf(term)
                for chunk_id, term_count in self.postings[term].items():
                    doc_length = self.doc_lengths[chunk_id]
                    numerator = term_count * (self.k1 + 1)
                    #avg_doc_length can be zero if there are no documents, so we handle that case
                    length_norm = 1 - self.b + self.b * (doc_length / self.avg_doc_length) if self.avg_doc_length > 0 else 1
                    denominator = term_count + self.k1 * length_norm
                    score = idf_score * (numerator / denominator)
                    scores[chunk_id] = scores.get(chunk_id, 0) + score
        return scores

    def search(self, query, top_k=5):
        """
        Searches for the top-k relevant chunks based on the given query using BM25 scoring.
        
        Args:
            query (str): The search query.
            top_k (int): The number of top results to return.   

        Returns:
            list[tuple[Chunk, float]]: The top-k relevant chunks along with their BM25 scores, highest first.

        Raises:
            ValueError: If top_k is less than 1.
        """
        if top_k <= 0:
            raise ValueError("top_k must be at least 1.")
        scores = self.bm25_score(query)
        top_results = heapq.nlargest(top_k, scores.items(), key=lambda x: x[1])
        return [(self.chunks[chunk_id], score) for chunk_id, score in top_results]
    