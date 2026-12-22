# Spotify Playlist Generator 🎧

Creates a Spotify playlist of up to 50 random songs picked from your **Liked Songs**, using the Spotify Web API through the **spotipy** library.

## 📌 What you'll learn
- Logging in to an API with OAuth (`SpotifyOAuth`)
- Keeping secrets out of code with environment variables
- Reading your library and creating or updating playlists

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `spotipy`)
- A Spotify account

## 📌 Setup (one time)
1. Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard) and create an app.
2. In the app settings, add this **Redirect URI** exactly: `http://127.0.0.1:8888/callback` (Spotify no longer accepts `localhost`).
3. Copy the app's **Client ID** and **Client Secret** and set them as environment variables:
   - Windows (PowerShell):
     ```powershell
     $env:SPOTIPY_CLIENT_ID = "your-client-id"
     $env:SPOTIPY_CLIENT_SECRET = "your-client-secret"
     ```
   - macOS / Linux:
     ```bash
     export SPOTIPY_CLIENT_ID="your-client-id"
     export SPOTIPY_CLIENT_SECRET="your-client-secret"
     ```
   Never put these values in the code or commit them to GitHub.

## 📌 How to run
```bash
cd "Spotify Playlist Generator"
pip install -r requirements.txt
python "Spotify playlist generator.py"
```
The first time, a browser window opens so you can log in and allow access.

- **No argument:** a new private playlist called *"Random picks from my library"* is created.
- **With a playlist ID:** `python "Spotify playlist generator.py" <playlist_id>` replaces the songs in that playlist. (The ID is the part after `/playlist/` in the playlist's link.)

## 📌 Example
```
1. Believer - Imagine Dragons
2. Kesariya - Arijit Singh
...
Done! Added 50 songs: https://open.spotify.com/playlist/...
```

## 📌 How it works
1. The script asks Spotify how many songs are in your Liked Songs.
2. It picks up to `NUMBER_OF_SONGS` different random positions and fetches the song at each one.
3. It creates a playlist (or uses the one you passed) and fills it with those songs using `playlist_replace_items()`.

## 📌 Ideas to extend
- Choose the number of songs and the playlist name from the command line
- Only pick songs by a chosen artist
