# YouTube Video Downloader ⬇️

Download a YouTube video with Python. The script prints the video's title, thumbnail link, views and description, then downloads the video to the current folder using **yt-dlp**.

## 📌 What you'll learn
- Using a powerful third-party library (`yt-dlp`)
- Reading video information without downloading it
- Command-line arguments with `sys.argv`
- Checking for an installed program with `shutil.which`

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `yt-dlp` with the **Deno** JavaScript runtime, which yt-dlp now needs for YouTube)
- Optional: [ffmpeg](https://ffmpeg.org/download.html) for the highest quality (on Windows: `winget install ffmpeg`)

## 📌 How to run
```bash
cd "YouTube Video Downloader"
pip install -r requirements.txt
python main.py "https://www.youtube.com/watch?v=1MBR39rTEs8"
```
If you don't pass a URL, the script asks for one.

## 📌 Example
```
The Joy of Computing using Python Week 3 All Programming Assignments Solutions 2021 | NPTEL Course |
https://i.ytimg.com/vi_webp/1MBR39rTEs8/maxresdefault.webp
961
...
[download] 100% of    6.89MiB in 00:00:03 at 1.77MiB/s
```

## 📌 How it works
1. `ydl.extract_info(url, download=False)` gets the video's details without downloading.
2. **With ffmpeg installed:** the best video and best audio are downloaded and merged into one MP4 (up to 1080p or higher).
   **Without ffmpeg:** the best single file that already contains video and audio is downloaded (usually 360p).
3. The file is saved as `<video title>.mp4`.

> **Note:** This project used `pytube` before. It stopped working after YouTube changed its site, so it was replaced with `yt-dlp`, which is actively maintained.

## 📌 Use responsibly
Only download videos you have permission to download, and respect YouTube's Terms of Service and creators' rights.

## 📌 Ideas to extend
- Download only the audio as MP3 (`"format": "bestaudio"` plus an ffmpeg post-processor)
- Download a whole playlist
