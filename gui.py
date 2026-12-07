import tkinter as tk
from tkinter import ttk
from core.library import Library

class StudyMateGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("StudyMate")
        self.library = Library()
        self.current_doc = None

        # Create the main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky="nsew")

        # Configure grid weights for resizing
        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)


if __name__ == "__main__":
    root = tk.Tk()
    app = StudyMateGUI(root)
    root.mainloop()