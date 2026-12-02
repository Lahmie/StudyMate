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
    # Use regex to split text into sentences based on punctuation marks
    sentence_split = re.split(r'(?<=[.!?])\s+', text)
    return [sentence.strip() for sentence in sentence_split if sentence.strip()]

def generate_response(query, chunks_with_scores, index, n=2):
    """
    Generates a response based on the query and the top relevant chunks.
    
    Args:
        query (str): The search query.
        chunks_with_scores (list): A list of tuples containing Chunk objects and their corresponding scores.
        index (BM25Index): The BM25Index object containing the indexed chunks.
        n (int): The number of top relevant chunks to consider for generating the response.

    Returns:
        str: The generated response based on the query and relevant chunks.

    """

    query_terms = set(tokenize(query))
    scored_chunks = {} #sentence -> (score, chunk_id)

    for chunk, score in chunks_with_scores:
        sentences = split_into_sentences(chunk.text)
        for sentence in sentences:
            matched = query_terms.intersection(set(tokenize(sentence)))
            print(f"Sentence: {sentence}, Matched: {matched}")
            score = sum(index.idf(term) for term in matched)
            if score > 0 and sentence not in scored_chunks:
                scored_chunks[sentence] = (score, chunk.id)

    if not scored_chunks:
        return "No relevant information found in the top chunks."

    # Sort sentences by score in descending order
    sorted_sentences = sorted(scored_chunks.items(), key=lambda x: x[1][0], reverse=True)
    response_sentences = [sentence for sentence, (score, chunk_id) in sorted_sentences[:n]]
    return " ".join(response_sentences)
