# Acronym Generator 🔤

An acronym is a short form made from the first letters of the words in a phrase, such as **NLP** for *Natural Language Processing*. This script turns any sentence you type into its acronym.

## 📌 What you'll learn
- Taking user input with `input()`
- Splitting text into words (here with a regular expression, so punctuation is ignored)
- Looping over a list and building a string

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Acronym Generator"
python acronym.py
```

## 📌 Example
```
Enter your sentence: Portable Network Graphics
PNG
```
Punctuation and hyphens are handled too: `state-of-the-art` → `SOTA`, `Hello, World!` → `HW`.

## 📌 How it works
1. `re.findall(r"[^\W_]+", user_input)` returns every word made of letters or digits, skipping spaces, commas, hyphens and other punctuation.
2. For each word we take the first character `word[0]`, make it uppercase with `.upper()`, and add it to `acronym`.
3. If the sentence had no words at all, a friendly message is shown instead of an empty result.

## 📌 Ideas to extend
- Ignore small words like "of", "and" and "the" (e.g. *Bank of America* → **BA**)
- Let the user choose whether to keep or skip those words
