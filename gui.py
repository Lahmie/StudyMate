"""
GenAI acknowledgement:

Claude(Anthropic) was used as a reviewer. It reviewed the code I wrote and pointed out bugs and possible improvements.

GPT-4 was used to improve the docstrings for the functions in this file.
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from core.library import Library
from core.storage import load_library, save_library

class StudyMateGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("StudyMate")
        self.root.geometry("950x580")
        self.root.minsize(720, 420)
        self.current_doc = None
        try:
            self.library = load_library()
        except ValueError as e:
            messagebox.showerror("Error", f"Error loading library: {e}\n\nStarting with an empty library.")
            self.library = Library()

        # Create the main frame first, then add the left and right frames inside it.
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky="nsew")

        # Configure grid weights for resizing
        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(1, weight=1)
        
        self.build_gui()
        self.refresh_documents()

    def add_document(self):
        path = filedialog.askopenfilename(
            title="Select Document",
            filetypes=[("Supported Files", "*.pdf *.txt")]
        )
        if not path:
            return

        self.status_label.config(text=f"Status: Adding document '{path}'...")
        self.root.update_idletasks()  # Update the GUI to show the status change

        try:
            self.current_doc = self.library.add_document(path)
        except (FileNotFoundError, ValueError) as e:
            self.refresh_documents()
            messagebox.showerror("Error", str(e))
            return
        save_library(self.library)
        self.refresh_documents()
        self.status_label.config(text=f"Status: Document '{path}' added successfully.")

    def remove_document(self):
        if not self.current_doc:
            messagebox.showinfo("Info", "No document selected. Please select a document first.")
            return
        if not messagebox.askyesno("Confirm", f"Are you sure you want to remove '{self.current_doc}'?"):
            return

        try:
            self.library.remove_document(self.current_doc)
        except KeyError as e:
            messagebox.showerror("Error", e.args[0])
            return

        save_library(self.library)
        self.current_doc = None
        self.refresh_documents()
        self.clear_answer()
        self.status_label.config(text=f"Status: Removed {self.current_doc}. No document selected.")

    def on_select_document(self, event):
        selected_item = self.doc_listbox.curselection()
        if selected_item:
            self.current_doc = self.doc_listbox.get(selected_item[0])
            self.status_label.config(text=f"Status: Selected: {self.current_doc}")

    def ask_question(self):
        if not self.current_doc:
            messagebox.showwarning("Info", "No document selected. Please select a document first.")
            return
        query = self.question_entry.get()
        if not query.strip():
            messagebox.showwarning("Info", "Query cannot be empty. Please enter a valid question.")
            return
        try:
            response = self.library.answer_query(query, self.current_doc)

        except (KeyError, ValueError) as e:
            messagebox.showerror("Error", e.args[0])
            return
        
        self.answer_text.config(state="normal")
        self.answer_text.delete(1.0, tk.END)

        if response:
            for answer, chunk in response:
                self.answer_text.insert(tk.END, f"Answer: {answer}\n", "answer")
                self.answer_text.insert(tk.END, f"Source: {chunk.doc_name}, Chunk ID: {chunk.id}\n\n", "source")
        else:
            self.answer_text.insert(tk.END, "No relevant information found in this document.")
        self.answer_text.config(state="disabled")
        

    def list_documents(self):
        documents = self.library.list_documents()
        if documents:
            print("Documents in the library:")
            for name, chunk_count in documents:
                print(f"{name}: {chunk_count} chunks")
        else:
            print("No documents in the library.")

    def refresh_documents(self):
        self.doc_listbox.delete(0, tk.END)
        for ix, (name, _) in enumerate(self.library.list_documents()):
            self.doc_listbox.insert(tk.END, name)
            if name == self.current_doc:
                self.doc_listbox.selection_set(ix)

        if self.current_doc:
            self.status_label.config(text=f"Status: Selected: {self.current_doc}")
        else:
            self.status_label.config(text="Status: No document selected.")
                
    def clear_answer(self):
        self.question_entry.delete(0, tk.END)
        self.answer_text.config(state="normal")
        self.answer_text.delete(1.0, tk.END)
        self.answer_text.config(state="disabled")
        self.question_entry.focus_set()

    def build_gui(self):
        # Left frame for documents
        self.left_frame = ttk.LabelFrame(self.main_frame, padding="8", text="Documents")
        self.left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        self.left_frame.grid_rowconfigure(0, weight=1)

        self.doc_listbox = tk.Listbox(self.left_frame, exportselection=False, width=34, font=("Segoe UI", 12), activestyle="none")
        self.doc_listbox.grid(row=0, column=0, sticky="nsew")
        self.doc_listbox.bind("<<ListboxSelect>>", self.on_select_document)

        add_button = ttk.Button(self.left_frame, text="Add", command=self.add_document)
        add_button.grid(row=1, column=0, sticky="ew", pady=(8, 4))

        remove_button = ttk.Button(self.left_frame, text="Remove", command=self.remove_document)
        remove_button.grid(row=2, column=0, sticky="ew")

        # Right frame for question and answer
        self.right_frame = ttk.LabelFrame(self.main_frame, padding="8", text="Question & Answer")
        self.right_frame.grid(row=0, column=1, sticky="nsew")
        self.right_frame.grid_rowconfigure(1, weight=1)
        self.right_frame.grid_columnconfigure(1, weight=1)

        question_label = ttk.Label(self.right_frame, text="Question:")
        question_label.grid(row=0, column=0, sticky="w")

        self.question_entry = ttk.Entry(self.right_frame)
        self.question_entry.grid(row=0, column=1, sticky="ew", padx=6)

        ask_button = ttk.Button(self.right_frame, text="Ask", command=self.ask_question)
        ask_button.grid(row=0, column=2, sticky="ew")

        clear_button = ttk.Button(self.right_frame, text="Clear", command=self.clear_answer)
        clear_button.grid(row=0, column=3, sticky="ew", padx=(4, 0))

        self.question_entry.bind("<Return>", lambda event: self.ask_question())

        self.answer_text = scrolledtext.ScrolledText(
            self.right_frame, wrap="word", state="disabled",
            font=("Segoe UI", 12), padx=12, pady=10, relief="flat", borderwidth=1
            )
        self.answer_text.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(8, 0))
        self.answer_text.tag_configure("answer", spacing3=4)
        self.answer_text.tag_configure("source", foreground="gray", font=("Segoe UI", 10, "italic"), spacing3=12)

        # Configure grid weights for resizing
        self.main_frame.grid_rowconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(1, weight=1)

        # Status label at the bottom
        self.status_label = ttk.Label(self.main_frame, text="Status: No document selected.")
        self.status_label.grid(row=1, column=0, columnspan=2, sticky="ew")

if __name__ == "__main__":  
    root = tk.Tk()
    app = StudyMateGUI(root)
    root.mainloop()