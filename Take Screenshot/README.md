# Take Screenshot 📸

A screenshot (screen capture) is an image of what's on your screen. This script takes one with Python and saves it as a PNG file.

## 📌 What you'll learn
- Installing and using **pyautogui**
- Creating timestamped file names with `datetime`

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `pyautogui`)
- Linux only: install `scrot` (e.g. `sudo apt install scrot`)

## 📌 How to run
```bash
cd "Take Screenshot"
pip install -r requirements.txt
python Screenshot.py
```

## 📌 Example
```
Save screenshot as [screenshot_20261222_183005.png]:
Screenshot saved as screenshot_20261222_183005.png
```
Press Enter to use the default timestamped name, or type a full path such as `C:\Users\you\Desktop\screenshot1.png`.

## 📌 How it works
- `pyautogui.screenshot()` captures the whole screen and returns an image.
- `.save(location)` writes it to disk; the file extension (`.png`, `.jpg`) decides the format.

### What else can PyAutoGUI do?
- Move the mouse, click and type in other applications
- Send keyboard shortcuts
- Find an image (like a button) on the screen
- Show simple message boxes

## 📌 Ideas to extend
- Capture only part of the screen: `pyautogui.screenshot(region=(0, 0, 800, 600))`
- Take a screenshot every few seconds
