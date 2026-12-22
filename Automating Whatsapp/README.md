# Automating WhatsApp 📲

Schedule a WhatsApp message from Python. The script opens WhatsApp Web in your browser at the chosen time and sends the message for you, using the **pywhatkit** library.

## 📌 What you'll learn
- Using a third-party automation library
- Working with times using `datetime` and `timedelta`
- Default values for optional input

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `pywhatkit`)
- A browser where you are logged in to [WhatsApp Web](https://web.whatsapp.com) (scan the QR code once)

## 📌 How to run
```bash
cd "Automating Whatsapp"
pip install -r requirements.txt
python "Automate Whatsapp.py"
```

## 📌 Example
```
Let's Automate Whatsapp!
Phone number (with country code, e.g. +91...): +919876543210
Message: Hello from Python!
Send at (HH:MM, 24-hour) [18:42]:
```
Press Enter at the last question to send the message in 2 minutes.

## 📌 How it works
- `pywhatkit.sendwhatmsg(phone, message, hour, minute)` waits until the given time, opens WhatsApp Web, types the message and sends it. The tab closes automatically afterwards.
- The phone number **must include the country code** (for example `+91` for India).
- WhatsApp Web needs a little time to load, so the time must be at least a minute or two in the future.

## 📌 Notes
- Don't use the mouse or keyboard while the message is being sent.
- This relies on WhatsApp Web's layout, so it may stop working if WhatsApp changes it. Use it responsibly and don't spam.

## 📌 Ideas to extend
- Send the same message to a list of numbers from a CSV file
- Send a message to a WhatsApp group with `pywhatkit.sendwhatmsg_to_group()`
