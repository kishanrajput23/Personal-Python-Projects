import os
import sys

import cv2
from matplotlib import pyplot as plt

# Look for the files next to this script, so it works from any folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Opening image (pass another image path as an argument to try your own)
image_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE_DIR, "image.jpg")
img = cv2.imread(image_path)
if img is None:
    sys.exit(f"Could not open image: {image_path}")

# OpenCV opens images as BGR
# but we want it as RGB We'll
# also need a grayscale version
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)


# Use minSize because for not
# bothering with extra-small
# dots that would look like STOP signs
stop_data = cv2.CascadeClassifier(os.path.join(BASE_DIR, 'stop_data.xml'))

found = stop_data.detectMultiScale(img_gray,
                                   minSize=(20, 20))

# Don't do anything if there's
# no sign
amount_found = len(found)
print(f"Stop signs found: {amount_found}")

if amount_found != 0:

    # There may be more than one
    # sign in the image
    for (x, y, width, height) in found:

        # We draw a green rectangle around
        # every recognized sign
        cv2.rectangle(img_rgb, (x, y),
                      (x + width, y + height),
                      (0, 255, 0), 5)

# Creates the environment of
# the picture and shows it
plt.subplot(1, 1, 1)
plt.imshow(img_rgb)
plt.show()
