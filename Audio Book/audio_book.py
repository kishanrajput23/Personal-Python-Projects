import sys

import pyttsx3
from pypdf import PdfReader

# Pass the PDF path as an argument, or type it when asked:
#   python audio_book.py "C:\path\to\book.pdf"
pdf_path = sys.argv[1] if len(sys.argv) > 1 else input("Enter the path of the PDF file: ").strip().strip('"')

try:
    pdfReader = PdfReader(pdf_path)
except FileNotFoundError:
    sys.exit(f"File not found: {pdf_path}")

speaker = pyttsx3.init()

for page_number, page in enumerate(pdfReader.pages, start=1):
    text = page.extract_text()
    if not text or not text.strip():
        continue  # skip empty or image-only pages
    print(f"Reading page {page_number} of {len(pdfReader.pages)}...")
    speaker.say(text)
    speaker.runAndWait()

speaker.stop()
