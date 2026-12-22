# Language Translator 🌐

A desktop translator app built with **Tkinter**. Type text on the left, choose a language, click **Translate**, and the translation appears on the right. It supports more than 100 languages.

## 📌 What you'll learn
- Building a GUI with Tkinter: `Text` boxes, `ttk.Combobox` dropdowns and buttons
- Using a translation library (**deep-translator**)
- Falling back to a second service when the first one fails

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `deep-translator`)
- An internet connection
- Linux only: Tkinter may need `sudo apt install python3-tk`

## 📌 How to run
```bash
cd "Language Translator"
pip install -r requirements.txt
python python-language-translator.py
```

## 📌 How to use
1. Type or paste text in the **Enter Text** box.
2. Choose the input language on the left, or keep **auto detect**.
3. Choose the output language on the right and click **Translate**.

## 📌 How it works
- `GoogleTranslator().get_supported_languages(as_dict=True)` provides the list of languages for the dropdowns.
- `GoogleTranslator(source=..., target=...).translate(text)` does the translation.
- If Google is unavailable (for example because of rate limits), the app automatically tries the free **MyMemory** service instead. If both fail, a message is shown in the output box.

> **Note:** This project used the `googletrans` library before. It is unofficial and often breaks, so it was replaced with `deep-translator`.

## 📌 Ideas to extend
- Add a button that swaps the input and output languages
- Read the translation aloud with `pyttsx3`

## 📌 Credits
Based on the Project Gurukul language translator tutorial.
