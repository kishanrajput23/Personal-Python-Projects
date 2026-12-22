# Alarm Clock ⏰

A console alarm clock: enter a date and time, and when that moment arrives the script plays a song or ringtone of your choice (or beeps if you don't choose one).

## 📌 What you'll learn
- Parsing dates and times with `datetime.strptime`
- Comparing `datetime` objects and waiting efficiently with `time.sleep`
- Opening a file with the default app on Windows, macOS and Linux

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Alarm Clock"
python main.py
```

## 📌 Example
```
Enter the date (DD/MM/YYYY) = 25/12/2026
Enter the time (HH:MM:SS, 24-hour format) = 07:30:00
Enter the path of a song/ringtone (leave empty for a beep) = C:\Users\you\Music\alarm.mp3
Alarm set for 25 December 2026 at 07:30:00. Keep this window open.
Wake up! ⏰
```
> 💡 To test it, set the time one or two minutes from now.

## 📌 How it works
1. The date and time you type are combined and converted into a `datetime` object. Invalid input or a time in the past shows a clear message.
2. If you entered a sound file, the script checks that it exists **before** waiting, so you don't find out about a typo when the alarm should ring.
3. The script sleeps in one-second steps until the alarm time. This uses almost no CPU, unlike checking the clock in a tight loop.
4. At the alarm time the song opens in your default music player (`os.startfile` on Windows, `open` on macOS, `xdg-open` on Linux), or the terminal bell rings five times.

## 📌 Ideas to extend
- Add a snooze option
- Build a small Tkinter window for setting alarms
- Support multiple alarms
