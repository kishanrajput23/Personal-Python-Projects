# Print Colored Text 🌈

The **colorama** module makes it easy to print coloured text in the terminal, and it works on Windows, macOS and Linux.

<img src="Colorama.png" alt="Coloured text printed with colorama" width="700">

## 📌 What you'll learn
- Installing and using a third-party module
- Foreground colours (`Fore`), background colours (`Back`) and styles (`Style`)

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `colorama`)

## 📌 How to run
```bash
cd "Colored Text"
pip install -r requirements.txt
python Colored_Text.py
```

## 📌 How it works
Colorama provides readable names for the special ANSI codes that terminals use for colours:

| Option | Values |
|---|---|
| `Fore` (text colour) | `BLACK`, `RED`, `GREEN`, `YELLOW`, `BLUE`, `MAGENTA`, `CYAN`, `WHITE` |
| `Back` (background) | the same colours |
| `Style` | `DIM`, `NORMAL`, `BRIGHT`, `RESET_ALL` |

```python
print(Fore.RED + Back.GREEN + "This Is Our Coding Buddies Channel")
```
Colours stay on until you change them, so the script ends with `print(Style.RESET_ALL)` to return the terminal to normal.

On Linux and macOS terminals understand these codes natively. On older Windows terminals, `colorama.init()` translates them so they still work.

## 📌 Ideas to extend
- Print a rainbow by cycling through the colours
- Highlight errors in red and success messages in green in your other projects
