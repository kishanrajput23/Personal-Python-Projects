# Basic Web Scraping 🕸️

A first step into web scraping: download a web page, print its HTML, show it in a nicely indented form, and list all the images on the page.

## 📌 What you'll learn
- Downloading a page with **requests** (with a timeout and error handling)
- Parsing HTML with **BeautifulSoup**
- Finding tags with `find_all()`

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `requests` and `beautifulsoup4`)

## 📌 How to run
```bash
cd "Basic Web Scraping"
pip install -r requirements.txt
python "basic web scraping.py"
```

## 📌 Example
```
Enter the url: example.com
<!doctype html>
<html>
<head>
    <title>Example Domain</title>
...
[]
Number of images: 0
```

## 📌 How it works
1. If you type a URL without `https://`, it is added for you.
2. `requests.get(link, timeout=15)` downloads the page; `raise_for_status()` stops with a clear message if the page returns an error (like 404).
3. `BeautifulSoup(page.text, 'html.parser')` parses the HTML. `prettify()` prints it with indentation and `find_all('img')` returns every `<img>` tag.

## 📌 Scrape responsibly
Always check a website's `robots.txt` and terms of use, and don't send lots of requests quickly.

## 📌 Ideas to extend
- Print only the image URLs (`img.get("src")`) or all the links (`a` tags)
- Download every image on the page (see the [Downloading Image](../Downloading%20Image/) project)
