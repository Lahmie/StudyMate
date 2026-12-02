from core.library import Library

def main():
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
            
            try:
                current_doc = library.add_document(path)
                print(f"Document '{current_doc}' added successfully.")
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
            doc_name = input("Enter the name of the document to select: ")
            if doc_name in library.documents:
                current_doc = doc_name
                print(f"Document '{current_doc}' selected.")
            else:
                print(f"No document found with the name '{doc_name}'.")

        elif choice == "4":
            if not current_doc:
                print("No document selected. Please select a document first.")
                continue
            query = input("Enter your question: ")
            try:
                results = library.search(query, current_doc)
                if results:
                    for chunk, score in results:
                        print(f"Chunk ID: {chunk.id}, Score: {score:.4f}, Text: {chunk.text[:100]}...")
                else:
                    print("No relevant chunks found.")
            except KeyError as e:
                print(e)
            except ValueError as e:
                print(e)

        elif choice == "5":
            doc_name = input("Enter the name of the document to remove: ")
            try:
                library.remove_document(doc_name)
                if current_doc == doc_name:
                    current_doc = None
                print(f"Document '{doc_name}' removed successfully.")
            except KeyError as e:
                print(e)

        elif choice == "0":
            print("Exiting StudyMate.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()