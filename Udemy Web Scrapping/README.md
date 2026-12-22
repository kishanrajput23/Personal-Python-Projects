# Udemy Web Scraping 🧾

> ⚠️ **Archived example:** Udemy now blocks automated requests (the site responds with *HTTP 403 Forbidden*), so this script no longer collects live data. It stops with a clear message instead. The code is kept as a learning example, and [`udemy.csv`](udemy.csv) shows the output it used to produce.

This scraper collected the top courses in every Udemy category (name, description, author, rating and price) and saved them to a CSV file.

## 📌 What you'll learn
- Combining **BeautifulSoup** (for HTML pages) with a website's JSON API
- Reading JSON responses with the `json` module
- Writing rows to a CSV file with `csv.writer`
- Why scrapers break: websites change their pages and add bot protection

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `requests`, `beautifulsoup4` and `lxml`)

## 📌 How to run
```bash
cd "Udemy Web Scrapping"
pip install -r requirements.txt
python Udemy.py
```
Expected result today:
```
Udemy refused the request (HTTP 403). The existing udemy.csv was left unchanged as sample output.
```

## 📌 How it worked
1. Download Udemy's home page and find the category links with a CSS selector.
2. For each category, read its ID from the page and call Udemy's courses API.
3. Call the pricing API for those courses.
4. Write one row per course to `udemy.csv`.

## 📌 Try it on a scraping-friendly site
The same techniques work on sites built for practice, such as [books.toscrape.com](https://books.toscrape.com) and [quotes.toscrape.com](https://quotes.toscrape.com). Always check a site's terms of use and `robots.txt` before scraping it.
