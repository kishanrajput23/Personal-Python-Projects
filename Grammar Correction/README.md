# Grammar Correction ✍️

Tools like Grammarly fix spelling and grammar mistakes as you write. This script does the same in a few lines of Python using **LanguageTool**, a free and open-source grammar checker.

## 📌 What you'll learn
- Using a third-party library that talks to an online API
- Handling errors from network services with `try` / `except`

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `language-tool-python`)
- An internet connection

## 📌 How to run
```bash
cd "Grammar Correction"
pip install -r requirements.txt
python main.py
```

## 📌 Example
```
Enter your text: He go to school yesterday and buyed a apple.
He goes to school yesterday and bought an apple.
```

## 📌 How it works
- `LanguageToolPublicAPI("en-US")` connects to the free public LanguageTool server, so you don't need Java or a large download.
- `tool.correct(text)` returns the text with every suggested fix applied.
- The free API allows about 20 requests per minute. If you hit the limit or are offline, the script explains what happened instead of crashing.

> **Note:** This project used the `gingerit` library before, but the service it depended on stopped working, so it was replaced with LanguageTool.

## 📌 Ideas to extend
- Show each mistake and its suggestions with `tool.check(text)` instead of fixing everything automatically
- Check other languages, e.g. `LanguageToolPublicAPI("de-DE")`
- Correct a whole text file
