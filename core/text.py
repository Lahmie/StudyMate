"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.

GPT-4 was used to improve the docstrings for the functions in this file.
"""

#Text processing utilities for the core module.
from dataclasses import dataclass
import re

STOPWORDS = {'a', 'an', 'are', 'as', 'from', 'that', 'is', 'the', 'of', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'with', 'by',
             "when", "where", "how", "what", "which", "who", "whom", "whose", "why", "if", "then", "else", "than", "too", "very",
             "not", "no", "nor", "so", "yet", "after", "before", "while", "during", "until", "unless", "although", "though", "even", "once", "since", "because",
             "about", "above", "below", "under", "over", "between", "among", "within", "without", "against", "toward", "towards", "upon", "onto", "off", "out", "into", "through", "across",
             "all", "any", "both", "each", "few", "more", "this", "that", "these", "those", "such", "some", "most", "many", "several", "like"}
def tokenize(text):
    """
    Tokenizes the input text into a list of words.
    
    Args:
        text (str): The input text to tokenize.
        
    Returns:
        list: A list of words in lowercase, without punctuations and stopwords extracted from the input text.
    """
    # Convert to lowercase
    text = text.lower()
    # Replace punctuations with spaces
    text = re.sub(r'[^\w\s]', ' ', text)
    # Split into words
    words = text.split()
    words = [word for word in words if len(word) > 1 and word not in STOPWORDS]
    return words

@dataclass
class Chunk:
    """
    Represents a chunk of text with its associated metadata.
    
    Attributes:
        id (int): The unique identifier for the chunk.
        text (str): The text content of the chunk.
        doc_name (str): The name of the document from which the chunk was extracted.
        position (int): The position of the chunk within the document.
    """
    id: int
    text: str
    doc_name: str
    position: int


def create_chunks(
        text: str, 
        doc_name: str, 
        chunk_size: int = 80, 
        overlap: int = 20) -> list[Chunk]:
    """
    Splits the input text into word-based chunks of specified size with a given overlap.
    
    Args:
        text (str): The input text to split into chunks.
        doc_name (str): The name of the document from which the text is extracted.
        chunk_size (int): The maximum size of each chunk.
        overlap (int): The number of overlapping characters between consecutive chunks.
        
    Returns:
        list: A list of Chunk objects representing the text chunks.
    """
    
    if chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer.")
    if overlap < 0:
        raise ValueError("overlap must be a non-negative integer.")
    if overlap >= chunk_size:
        raise ValueError("overlap must be less than chunk_size.")

    words = [w for w in text.split(" ") if w]  #Split on spaces and remove empty strings
    chunks = []
    step = chunk_size - overlap
    start = 0

    for start in range(0, len(words), step):
        chunk_words = words[start:start + chunk_size]
        if not chunk_words:
            break

        chunks.append(Chunk(
            id=len(chunks),
            text=' '.join(chunk_words),
            doc_name=doc_name,
            position=start
            )
        )

        if start + chunk_size >= len(words):
            break

    return chunks
    
