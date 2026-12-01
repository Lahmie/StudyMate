from core.index import BM25Index
from core.text import Chunk, create_chunks
from core.loader import load_document


class Library:
    def __init__(self):
        self.documents: dict[str, BM25Index] = {} #each document name maps to its corresponding BM25Index

    def add_document(self, path: str):
        """
        Loads a document from the specified path, chunks its content, and adds it to the library.
        
        Args:
            path (str): The file path of the document to be added.



        Raises:
            FileNotFoundError: If the file path is not provided or does not exist.
            ValueError: If a document with the same name already exists.

        Returns:
            str: The name of the added document.
        """
        file_name, content = load_document(path)
        if file_name in self.documents:
            raise ValueError(f"A document with the name '{file_name}' already exists.")
        
        chunks = create_chunks(content, file_name)
        index = BM25Index()
        index.build_index(chunks)
        self.documents[file_name] = index
        return file_name

    def remove_document(self, name: str):
        """
        Removes a document from the library by its name.

        Args:
            name (str): The name of the document to be removed.
        Raises:
            KeyError: If the document with the specified name does not exist.
        """
        if name not in self.documents:
            raise KeyError(f"No document found with the name '{name}'.")
    
        del self.documents[name]

        
    def list_documents(self):
        """
        Lists all documents in the library along with their chunk counts.

        Returns:
            list[tuple[str, int]]: A list of tuples containing document names and their corresponding chunk counts.
        """
        return sorted((name, len(index.chunks)) for name, index in self.documents.items())

    def search(self, query: str, doc_name: str, k: int = 5) -> list[tuple[Chunk, float]]:
        """
        Searches for the top-k relevant chunks based on the given query using the BM25 index.

        Args:
            query (str): The search query.
            doc_name (str): The name of the document to search within.
            k (int): The number of top results to return.

        Raises:
            KeyError: If the library is empty and no documents have been added or document name is not found.
            ValueError: If k is less than 1.
        
        Returns:
            list[tuple[Chunk, float]]: The top-k relevant chunks along with their BM25 scores.
        """
        if not self.documents:
            raise KeyError("The library is empty. Please add documents before searching.")

        if doc_name not in self.documents:
            raise KeyError(f"No document found with the name '{doc_name}'.")

        return self.documents[doc_name].search(query, top_k=k)
