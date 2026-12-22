import os
import random
import sys

import spotipy
from spotipy.oauth2 import SpotifyOAuth

# Number of random songs from your "Liked Songs" to put in the playlist
NUMBER_OF_SONGS = 50

# The scopes that we need to read your library and write playlists.
SCOPE = "user-library-read playlist-modify-public playlist-modify-private"

# Spotify no longer accepts "localhost" redirect URIs, so default to the loopback address.
# Add exactly this URI to your app in the Spotify Developer Dashboard.
os.environ.setdefault("SPOTIPY_REDIRECT_URI", "http://127.0.0.1:8888/callback")

missing = [name for name in ("SPOTIPY_CLIENT_ID", "SPOTIPY_CLIENT_SECRET") if not os.environ.get(name)]
if missing:
    sys.exit("Please set these environment variables first: " + ", ".join(missing) + "\nSee README.md for help.")

# Optionally pass an existing playlist ID to replace its songs; otherwise a new playlist is created.
playlist_id = sys.argv[1] if len(sys.argv) > 1 else None

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=SCOPE))

library_size = sp.current_user_saved_tracks(limit=1)["total"]
if library_size == 0:
    sys.exit("Your Liked Songs library is empty. Like a few songs on Spotify and try again.")

# Pick distinct random positions in your library and fetch the song at each one
tracks = []
for offset in random.sample(range(library_size), min(NUMBER_OF_SONGS, library_size)):
    results = sp.current_user_saved_tracks(limit=1, offset=offset)
    for item in results["items"]:
        track = item["track"]
        if track and track.get("id"):
            tracks.append(track["id"])
            print(f"{len(tracks)}. {track['name']} - {track['artists'][0]['name']}")

if playlist_id is None:
    user_id = sp.current_user()["id"]
    playlist = sp.user_playlist_create(user_id, "Random picks from my library", public=False)
    playlist_id = playlist["id"]

sp.playlist_replace_items(playlist_id, tracks)
print(f"\nDone! Added {len(tracks)} songs: https://open.spotify.com/playlist/{playlist_id}")
