import os
import sys
from urllib.parse import urlparse

import requests

url = input("Enter the URL of the image: ").strip()

try:
    post = requests.get(url, timeout=30)
    post.raise_for_status()
except requests.exceptions.RequestException as error:
    sys.exit(f"Download failed: {error}")

if not post.headers.get("Content-Type", "").startswith("image/"):
    sys.exit("That URL does not point to an image.")

# Use the file name from the URL, e.g. https://site.com/photos/cat.jpg -> cat.jpg
file_name = os.path.basename(urlparse(url).path) or "downloaded_image.jpg"

# file handling....
with open(file_name, 'wb') as file:
    file.write(post.content)
print(f"FILE DOWNLOADED SUCCESSFULLY as {os.path.abspath(file_name)}")
