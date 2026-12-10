"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.

GPT-4 was used to improve the docstrings for the functions in this file.
"""

import re
from core.text import tokenize


def split_into_sentences(text):
    """
    Splits the input text into sentences based on punctuation marks.
    
    Args:
        text (str): The input text to split into sentences.
        
    Returns:
        list: A list of sentences extracted from the input text.
    """
    # Use regex to split text into sentences based on punctuation marks, while also considering newlines and capital letters for better accuracy.
    sentence_split = re.split(r'(?<=[.!?])\s+|\n+(?=[A-Z•\-*])', text)
    return [sentence.strip() for sentence in sentence_split if sentence.strip()]

def generate_response(query, chunks_with_scores, index, n=1):
    """
    Selects a response based on the query and the top relevant chunks.
    
    Args:
        query (str): The search query.
        chunks_with_scores (list): A list of tuples containing Chunk objects and their corresponding scores.
        index (BM25Index): The BM25Index object containing the indexed chunks.
        n (int): The number of top relevant chunks to consider for generating the response.

    Returns:
        list: Up to n sentences that are most relevant to the query based on the BM25 scores of the chunks. Empty list if no relevant sentences are found.

    """

    query_terms = set(tokenize(query))
    scored_chunks = {} #sentence -> (sentence_score, chunk_score, chunk)

    for chunk, chunk_score in chunks_with_scores:
        sentences = split_into_sentences(chunk.text)
        for sentence in sentences:
            matched = query_terms.intersection(set(tokenize(sentence)))
            sentence_score = sum(index.idf(term) for term in matched)
            if sentence_score > 0 and sentence not in scored_chunks:
                scored_chunks[sentence] = (sentence_score, chunk_score, chunk)

    if not scored_chunks:
        return []

    # Sort sentences by score in descending order
    sorted_sentences = sorted(scored_chunks.items(), key=lambda x: x[1][0], reverse=True)
    response_sentences = [(sentence, chunk) for sentence, (_,_, chunk) in sorted_sentences[:n]]
    return response_sentences
