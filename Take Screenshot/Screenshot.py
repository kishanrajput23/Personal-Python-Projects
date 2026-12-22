import datetime

import pyautogui

default_name = datetime.datetime.now().strftime("screenshot_%Y%m%d_%H%M%S.png")

# Where to save the screenshot, e.g. C:\Users\you\Desktop\screenshot1.png (press Enter for the default)
location = input(f"Save screenshot as [{default_name}]: ").strip().strip('"') or default_name

myscreenshot = pyautogui.screenshot()
myscreenshot.save(location)
print(f"Screenshot saved as {location}")
