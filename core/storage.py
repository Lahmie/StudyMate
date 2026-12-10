import os
import json
from dataclasses import asdict

from core.text import Chunk
from core.index import BM25Index
from core.library import Library


DEFAULT_STORAGE_PATH = "data/library.json"


def save_library(library, path=DEFAULT_STORAGE_PATH):
    """
    Saves the library to a JSON file.

    Args:
        library (dict): The library to be saved.
        path (str): The file path where the library will be saved.
    """
    data = {
        name: [asdict(chunk) for chunk in index.chunks.values()]
        for name, index in library.documents.items()
    }

    directory = os.path.dirname(path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)

    tmp_path = path + ".tmp"
    with open(tmp_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    os.replace(tmp_path, path)  # Atomic operation to avoid corruption

def load_library(path=DEFAULT_STORAGE_PATH):
        """
        Loads the library from a JSON file.

        Args:
            path (str): The file path from where the library will be loaded.
        
        Returns:
            dict: The loaded library.
        """
        library = Library()
        if not os.path.exists(path):
            return library  # Return an empty library if the file doesn't exist

        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            raise ValueError("Saved library is corrupted") from e


        for name, chunk_dicts in data.items():
            chunks = [Chunk(**d) for d in chunk_dicts]
            index = BM25Index()
            index.build_index(chunks)
            library.documents[name] = index
        return library
    


    

