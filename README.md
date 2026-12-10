# StudyMate

StudyMate is an offline study assistant. You add your own notes as PDF or text files and ask questions about them. StudyMate finds the sentences in your notes that best answer the question and shows where in the document each one came from.

It runs entirely on your machine. It needs no internet connection, account or API key, and your notes never leave your computer. There are two interfaces with the same features: a command-line version and a desktop GUI built with Tkinter.

## Features

- **Add documents:** load `.pdf` or `.txt` files. The extension can be upper or lower case.
- **List and select documents:** see every document in your library and how many chunks it has been split into.
- **Ask questions:** type a question about the selected document and get the most relevant sentence back, with its source.
- **Remove documents:** delete a document from the library. You are asked to confirm first.
- **Automatic saving:** the library is saved after every add and remove, and reloaded the next time you start StudyMate.
- **Corrupted-file protection:** if the saved library can't be read, StudyMate moves it to a backup file and starts with an empty library, so your old data is never overwritten.

## How it works

1. **Loading:** text is extracted from the file (PDFs use `pypdf`).
2. **Chunking:** the text is split into overlapping chunks of 80 words, with 20 words of overlap, so that an answer isn't lost at a chunk boundary.
3. **Indexing:** each document gets a BM25 index. BM25 is a standard keyword-ranking algorithm that scores how relevant each chunk is to a query. Common words such as "the" and "and" are ignored.
4. **Answering:** the top 5 chunks are split into sentences. Each sentence is scored by how rare and important the matching query words are, and the best sentence is returned with its source document and chunk number.

## Requirements

- Python 3.9 or newer (developed and tested on Python 3.11)
- Tkinter, for the GUI. It is included with the standard Python installers for Windows and macOS. On Linux you may need to install it separately, for example `sudo apt install python3-tk`.
- The Python packages in `requirements.txt`

## Installation

1. Clone or download this repository and open a terminal in the project folder:

   ```bash
   git clone <repository-url>
   cd StudyMate
   ```

2. (Optional, recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running StudyMate

Run these commands from the project folder, because the library is saved relative to it (see [Where your data is saved](#where-your-data-is-saved)).

### Command-line version

```bash
python cli.py
```

You will see a menu:

```
StudyMate: current document: none selected
1. Add document
2. List documents
3. Select document
4. Ask a question
5. Remove document
0. Exit
```

A typical session:

1. Choose **1** and enter the path to a file, for example `C:\Users\you\Downloads\biology_notes.pdf`. You can paste the path with or without quotes. The new document becomes the current document.
2. Choose **4** and type a question, for example `What does photosynthesis produce?`
3. StudyMate prints the best matching sentence and its source (document name, chunk ID and position).
4. Choose **3** to switch to a different document, or **0** to exit. Pressing `Ctrl+C` also exits safely.

### GUI version

```bash
python gui.py
```

- **Add:** pick a `.pdf` or `.txt` file in the file dialog.
- **Documents list:** click a document to select it.
- **Question & Answer:** type a question and click **Ask**. The answer and its source appear below. **Clear** empties the answer box.
- **Remove:** removes the selected document after you confirm.
- The status bar at the bottom shows the current document and the result of the last action.

## Where your data is saved

The library is saved to `data/library.json` inside the project folder. It holds the extracted text, not the original files, so you can move or delete the originals after adding them. The `data/` folder is in `.gitignore`, so your notes are never committed.

If `data/library.json` is corrupted (for example, it was edited by hand or only partly written), StudyMate:

1. renames it to `data/library.json.bak`
2. shows an error message telling you where it was moved
3. starts with an empty library.

You can then inspect or repair the `.bak` file yourself. To reset StudyMate completely, delete the `data/` folder.

## Running the tests

The tests use `pytest`, which is included in `requirements.txt`. From the project folder:

```bash
pytest
```

There are tests for each core module (`loader`, `text`, `index`, `response`, `library` and `storage`), covering normal, boundary and invalid cases. They are in the `tests/` folder.

## Project structure

```
StudyMate/
├── cli.py              # Command-line interface
├── gui.py              # Tkinter desktop interface
├── core/
│   ├── loader.py       # Reads .pdf and .txt files
│   ├── text.py         # Tokenising, stopwords and chunking
│   ├── index.py        # BM25 search index
│   ├── response.py     # Picks the best sentences to answer a question
│   ├── library.py      # Manages the collection of documents
│   └── storage.py      # Saves and loads the library as JSON
├── tests/              # pytest test suite
├── requirements.txt
└── README.md
```

## Known limitations

- **Keyword matching, not understanding:** answers depend on your question sharing words with your notes. A question that uses synonyms ("plants make food") may not find a sentence worded differently ("photosynthesis produces glucose").
- **Answers are extracted, not generated:** StudyMate returns a sentence from your notes as written. It doesn't summarise or rephrase.
- **One document at a time:** each question searches only the selected document.
- **Scanned PDFs aren't supported:** PDFs that are images of text have no extractable text and are rejected.
- **Unique file names:** two files with the same name can't both be added, even from different folders. Rename one first.
- **English only:** the stopword list and sentence splitting assume English text.
- **Only one backup:** if the library becomes corrupted a second time, the new `.bak` file replaces the previous one.
- **Run from the project folder:** the save location is relative to the folder you run the command from.

## Acknowledgements

Generative AI was used during development as a reviewer, as recorded in the GenAI acknowledgement at the top of each code file.

- **Claude (Anthropic):** code reviewer
- **GPT-4:** improved docstrings in the `core` modules.
- **Claude:** helped review this README.