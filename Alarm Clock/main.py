import datetime
import os
import subprocess
import sys
import time


def play_sound(path):
    """Open the song/ringtone with the operating system's default music player."""
    if sys.platform == "win32":
        os.startfile(path)
    elif sys.platform == "darwin":
        subprocess.Popen(["open", path])
    else:
        subprocess.Popen(["xdg-open", path])


date_text = input("Enter the date (DD/MM/YYYY) = ").strip()
time_text = input("Enter the time (HH:MM:SS, 24-hour format) = ").strip()

try:
    alarm_time = datetime.datetime.strptime(f"{date_text} {time_text}", "%d/%m/%Y %H:%M:%S")
except ValueError:
    sys.exit("Invalid date or time. Example: 25/12/2026 and 07:30:00")

if alarm_time <= datetime.datetime.now():
    sys.exit("That time is already in the past. Please choose a time in the future.")

# Path of a song or ringtone on your computer, e.g. C:\Users\you\Music\alarm.mp3
sound_path = input("Enter the path of a song/ringtone (leave empty for a beep) = ").strip().strip('"')
if sound_path and not os.path.isfile(sound_path):
    sys.exit(f"File not found: {sound_path}")

print(f"Alarm set for {alarm_time:%d %B %Y at %H:%M:%S}. Keep this window open.")

# Sleep until the alarm time instead of checking in a busy loop (which would use 100% CPU)
while datetime.datetime.now() < alarm_time:
    remaining = (alarm_time - datetime.datetime.now()).total_seconds()
    time.sleep(min(max(remaining, 0), 1))

print("Wake up! ⏰")
if sound_path:
    play_sound(sound_path)
else:
    for _ in range(5):
        print("\a", end="", flush=True)  # terminal bell
        time.sleep(1)
