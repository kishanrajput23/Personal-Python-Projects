import shutil
import sys

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

# Video titles/descriptions often contain emoji; don't crash on terminals that can't display them
sys.stdout.reconfigure(errors="replace")

# Pass the URL as an argument or type it when asked:
#   python main.py "https://www.youtube.com/watch?v=1MBR39rTEs8"
url = sys.argv[1] if len(sys.argv) > 1 else input("Enter the URL of the YouTube video: ").strip()

try:
    with YoutubeDL({"quiet": True}) as ydl:
        video = ydl.extract_info(url, download=False)
except DownloadError as error:
    sys.exit(f"Could not load the video: {error}")

print(video.get("title"))    # prints the title of the youtube video

print(video.get("thumbnail"))    # prints the link of the youtube thumbnail image

print(video.get("view_count"))    # prints the views of the video

print(video.get("description"))    # prints the description of the video

# With ffmpeg installed: best video + best audio merged into one file (up to 1080p/4K).
# Without ffmpeg: the best single file that already contains both video and audio (usually 360p).
if shutil.which("ffmpeg"):
    options = {"format": "bv*+ba/b", "merge_output_format": "mp4", "outtmpl": "%(title)s.%(ext)s"}
else:
    print("Tip: install ffmpeg to download in the highest quality.")
    options = {"format": "best[ext=mp4]/best", "outtmpl": "%(title)s.%(ext)s"}

with YoutubeDL(options) as ydl:
    ydl.download([url])    # downloads the video in your current directory
