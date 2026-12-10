"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.
I wrote, adapted and tested all code in this file myself. 
"""
from core.library import Library
from core.storage import load_library, save_library

def select_document(library, auto_select=False):
    """
    Allows the user to select a document from the library.
    
    Args:
        library (Library): The Library instance containing documents.
        auto_select (bool): If True, automatically selects the first document if available.
        
    Returns:
        str: The name of the selected document or None if no document is selected.
    """
    documents = library.list_documents()
    if not documents:
        print("No documents available in the library.")
        return None

    if auto_select and len(documents) == 1:
        return documents[0][0]  # Automatically select the first document

    print("Available documents:")
    for idx, (name, chunk_count) in enumerate(documents, start=1):
        print(f"{idx}. {name} ({chunk_count} chunks)")

    while True:
        choice = input("Enter the number of the document to select (or 'q' to cancel): ").strip()
        if choice.lower() == 'q':
            return None
        try:
            index = int(choice) - 1
            if 0 <= index < len(documents):
                return documents[index][0]
            else:
                print("Invalid selection. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number or 'q' to cancel.")

def main():
    try:
        library = load_library()
    except ValueError as e:
        print(f"Error loading library: {e}")
        print("Starting with an empty library.")
        library = Library()
    current_doc = None

    while True:
        print(f"\nStudyMate: current document: {current_doc if current_doc else 'none selected'}")
        print("1. Add document")
        print("2. List documents")
        print("3. Select document")
        print("4. Ask a question")
        print("5. Remove document")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("supported file types: .pdf, .txt")
            path = input("Enter the path of the document to add: \n Example: C:\\Users\\pc\\Downloads\\notes.pdf\n").strip().strip('"')  # Remove any surrounding quotes
            if not path:
                print("Cancelled adding document. No path provided.")
                continue
            try:
                current_doc = library.add_document(path)
                print(f"Document '{current_doc}' added successfully.")
                save_library(library)
            except (FileNotFoundError, ValueError) as e:
                print(e)

        elif choice == "2":
            documents = library.list_documents()
            if documents:
                for name, chunk_count in documents:
                    print(f"{name}: {chunk_count} chunks")
            else:
                print("No documents in the library.")

        elif choice == "3":
            doc_name = select_document(library, auto_select=True)
            if doc_name:
                current_doc = doc_name
                print(f"Document '{current_doc}' selected.")
            else:
                print(f"No document selected.")

        elif choice == "4":
            if not current_doc:
                print("No document selected. Please select a document first.")
                continue
            query = input("Enter your question: ")
            if not query.strip():
                print("Query cannot be empty. Please enter a valid question.")
                continue
            try:
                response = library.answer_query(query, current_doc)

            except (KeyError, ValueError) as e:
                print(e)
                continue

            if response:
                for sentence, chunk in response:
                    print(f"\nAnswer:{sentence}")
                    print(f"Source: {chunk.doc_name}, Chunk ID: {chunk.id}, Position: {chunk.position}")
            else:
                print("No relevant information found in the document.")
            

        elif choice == "5":
            doc_name = select_document(library, auto_select=True)
            if not doc_name:
                print("No document selected. Removal canceled.")
                continue
            if input(f"Are you sure you want to remove '{doc_name}'? (y/n): ").strip().lower() != 'y':
                print("Document removal canceled.")
                continue
            library.remove_document(doc_name)
            save_library(library)
            print(f"Document '{doc_name}' removed successfully.")

            if current_doc == doc_name:
                current_doc = None
                print("Current document selection cleared.")
                

        elif choice == "0":
            print("Exiting StudyMate.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting StudyMate.")