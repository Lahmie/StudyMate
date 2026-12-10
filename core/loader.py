"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.

GPT-4 was used to improve the docstrings for the functions in this file.
"""
#upload utilities for loading and processing supported files
import os
from pypdf import PdfReader

def load_document(file_path) -> tuple[str, str]:
    """
    Loads a document from the specified file path and returns its content as a string.
    
    Args:
        file_path (str): The path to the file to be loaded.

    Returns:
        tuple[str, str]: A tuple containing the file name and its content as a string.
    Raises:
        ValueError: If the file type is unsupported.
    """
    #Missing file path
    if not file_path:
        raise FileNotFoundError("No file path provided.")
    
    #Path exists and is a file
    if not os.path.isfile(file_path):
        raise ValueError(f"The file {file_path} does not exist or is not a file.")
    
    #The file extension is a supported type
    file_extension = os.path.splitext(file_path)[1].lower()
    file_name = os.path.basename(file_path)
    
    if file_extension == '.txt':
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
        except UnicodeDecodeError:
            raise ValueError(f"Could not decode the file {file_path}. Please ensure it is a valid UTF-8 text file.")

    elif file_extension == '.pdf':
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PdfReader(file)
                content = "\n".join(page.extract_text() or "" for page in pdf_reader.pages)
        except Exception as e:
            raise ValueError(f"Could not extract text from the PDF file {file_path}. Error: {e}")
    else:
        raise ValueError(f"The file type {file_extension} is not supported.")

    content = content.strip()
    if not content:
        raise ValueError(f"The file {file_path} is empty or contains no extractable text.")
    return file_name, content