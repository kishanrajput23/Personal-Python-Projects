# Email Slicer ✉️

An email slicer splits an email address into its **username** and **domain name**. For example, `codingbuddies2021@gmail.com` → username `codingbuddies2021`, domain `gmail.com`.

## 📌 What you'll learn
- String methods: `strip()`, `count()`, `index()`
- String slicing (`text[:i]` and `text[i+1:]`)
- Validating input with a loop
- f-strings

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Email Slicer"
python Email_Slicer.py
```

## 📌 Example
```
Enter your email address codingbuddies2021@gmail.com
Your username is codingbuddies2021 and your domain name is gmail.com
```

## 📌 How it works
1. The input is stripped of extra spaces. If it doesn't contain exactly one `@` with text on both sides, the script asks again.
2. `emailId.index("@")` finds the position of `@`.
3. Everything **before** it is the username (`emailId[:index]`), and everything **after** it is the domain (`emailId[index + 1:]`).

## 📌 Ideas to extend
- Use `emailId.split("@")` instead of slicing
- Split the domain further into the name and extension (`gmail` and `com`)
- Process a whole list of email addresses from a file
