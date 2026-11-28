#Text processing utilities for the core module.
from dataclasses import dataclass
import re

STOPWORDS = {'a', 'an', 'are', 'as', 'from', 'that', 'is', 'the', 'of', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'with', 'by'}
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
    words = [word for word in words if word not in STOPWORDS]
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


def create_chunks(text, doc_name, chunk_size, overlap):
    """
    Splits the input text into chunks of specified size.
    
    Args:
        text (str): The input text to split into chunks.
        doc_name (str): The name of the document from which the text is extracted.
        chunk_size (int): The maximum size of each chunk.
        overlap (int): The number of overlapping characters between consecutive chunks.
        
    Returns:
        list: A list of Chunk objects representing the text chunks.
    """
    chunks = []
    start = 0
    chunk_id = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk_text = text[start:end]
        chunks.append(Chunk(id=chunk_id, text=chunk_text, doc_name=doc_name, position=start))
        chunk_id += 1
        start += chunk_size - overlap
    return chunks
