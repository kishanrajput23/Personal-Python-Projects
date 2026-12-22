# Stop Sign Detection 🛑

Detects stop signs in an image using **OpenCV** and a pre-trained Haar cascade, then shows the image with a green box around each sign it finds.

<img src="stop_recognition_output.png" alt="Detected stop sign with a green box" width="600">

## 📌 What you'll learn
- Loading images with OpenCV and converting colour spaces (BGR → RGB, grayscale)
- Object detection with a Haar cascade (`stop_data.xml`)
- Drawing rectangles and displaying images with **matplotlib**

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `opencv-python` 4.x and `matplotlib`)

> OpenCV 5 removed the Haar cascade classifier, so `requirements.txt` pins OpenCV to version 4.

## 📌 How to run
```bash
cd "Stop Sign Detection"
pip install -r requirements.txt
python Stop_sign_detection.py
```
This uses the included `image.jpg`. To test your own picture:
```bash
python Stop_sign_detection.py path/to/your_photo.jpg
```

## 📌 Example
```
Stop signs found: 1
```
A window then opens showing the image with the detected sign boxed in green.

## 📌 How it works
1. The image is loaded and converted to grayscale (for detection) and RGB (for display).
2. `cv2.CascadeClassifier('stop_data.xml')` loads a classifier trained to recognise stop signs.
3. `detectMultiScale(..., minSize=(20, 20))` returns the position and size of every sign, ignoring tiny matches.
4. A green rectangle is drawn around each one and matplotlib shows the result.

## 📌 Ideas to extend
- Detect stop signs live from your webcam
- Save the result image with `cv2.imwrite()`
