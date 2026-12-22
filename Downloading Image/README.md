# Downloading Image 🖼️

Download an image from the internet by pasting its URL. The image is saved in the current folder with its original file name.

## 📌 What you'll learn
- Downloading files with **requests**
- Checking HTTP status codes and content types
- Writing binary files with `open(..., 'wb')`
- Getting a file name from a URL with `urllib.parse`

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `requests`)

## 📌 How to run
```bash
cd "Downloading Image"
pip install -r requirements.txt
python Download_Image.py
```

## 📌 Example
```
Enter the URL of the image: https://www.python.org/static/img/python-logo.png
FILE DOWNLOADED SUCCESSFULLY as C:\Users\you\Downloads\python-logo.png
```

## 📌 How it works
1. `requests.get(url, timeout=30)` downloads the URL, and `raise_for_status()` stops with a clear message if the server returns an error (like 404).
2. The `Content-Type` header is checked to make sure the URL really points to an image and not a web page.
3. The file name is taken from the end of the URL (`python-logo.png`). If the URL doesn't contain one, `downloaded_image.jpg` is used.
4. The bytes are written to disk with `open(file_name, 'wb')`.

## 📌 Ideas to extend
- Download all images from a web page (combine with [Basic Web Scraping](../Basic%20Web%20Scraping/))
- Show a progress bar for large files
