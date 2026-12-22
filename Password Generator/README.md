# Password Generator 🔐

Generate as many strong random passwords as you want, at any length. Passwords use uppercase and lowercase letters, digits and symbols.

## 📌 What you'll learn
- Using the **`secrets`** module for security-sensitive randomness
- Building strings from `string.ascii_letters` and `string.digits`
- Validating numeric input
- Loops and `''.join()`

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Password Generator"
python "Password Generator.py"
```

## 📌 Example
```
Welcome to our Password Generator
=================================
Amount of Password generate: 3
Enter the length of Password Generate: 12

here is your Password
PtYgj&mUh#Be
l31iEl?2hpCh
YgCfrL1s*pNx
```

## 📌 How it works
1. `chars` contains every allowed character: `a-z`, `A-Z`, `0-9` and `!@#$%^&*?`.
2. You choose how many passwords to make and how long each should be. Invalid input is asked again.
3. Each character is picked with `secrets.choice(chars)`.

### Why `secrets` and not `random`?
The `random` module is designed for games and simulations, and its output can be predicted. The `secrets` module uses your operating system's secure random generator, which is what Python recommends for passwords and tokens.

## 📌 Ideas to extend
- Guarantee at least one uppercase letter, digit and symbol in each password
- Let the user exclude look-alike characters such as `l`, `1`, `O` and `0`
- Copy the password to the clipboard with `pyperclip`
