# Audio Book 🎧

An audiobook is a book read aloud. This script turns any PDF into an audiobook by reading its text out loud, page by page, using your computer's text-to-speech voice.

## 📌 What you'll learn
- Reading PDF files with **pypdf**
- Offline text-to-speech with **pyttsx3**
- Command-line arguments with `sys.argv`

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `pypdf` and `pyttsx3`)
- Linux only: install a speech engine, e.g. `sudo apt install espeak-ng`

## 📌 How to run
```bash
cd "Audio Book"
pip install -r requirements.txt
python audio_book.py "path/to/book.pdf"
```
If you don't pass a path, the script asks for one.

## 📌 Example
```
Reading page 1 of 12...
Reading page 2 of 12...
```

## 📌 How it works
1. `PdfReader(pdf_path)` opens the PDF, and `pdfReader.pages` gives every page.
2. `page.extract_text()` gets the text of each page. Pages without text (for example scanned images) are skipped.
3. `pyttsx3.init()` starts the speech engine; `say()` queues the text and `runAndWait()` speaks it.

> **Note:** This project used `PyPDF2` before. Its `PdfFileReader`, `getPage()` and `extractText()` functions were removed, so it now uses `pypdf`, the maintained successor.

## 📌 Ideas to extend
- Save the speech to an MP3 file with `engine.save_to_file()`
- Let the user choose the start page, voice and speaking speed
- Read scanned PDFs with OCR (e.g. `pytesseract`)
