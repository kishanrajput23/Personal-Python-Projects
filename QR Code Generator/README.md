# QR Code Generator 📱

**QR** stands for *Quick Response*: a grid of black squares that phone cameras can read instantly. This script turns any text or link into a QR code image.

<img src="youtube.svg" alt="Example QR code" width="200">

## 📌 What you'll learn
- Installing and using the **qrcode** library
- Saving images to a file

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `qrcode` with Pillow support)

## 📌 How to run
```bash
cd "QR Code Generator"
pip install -r requirements.txt
python QR-Code_Generator.py
```

## 📌 Example
```
Enter the text or URL for the QR code: https://github.com/kishanrajput23
File name to save as [qrcode.png]:
QR code saved as qrcode.png
```
Scan `qrcode.png` with your phone camera to open the link.

## 📌 How it works
- `qrcode.make(url)` encodes the text into a QR code image.
- `.save(file_name)` writes it as a PNG file. If you press Enter, it's saved as `qrcode.png`.

## 📌 Ideas to extend
- Change the colours: `qrcode.QRCode()` with `make_image(fill_color="blue", back_color="white")`
- Make a Wi-Fi QR code: `WIFI:T:WPA;S:<network name>;P:<password>;;`
- Read QR codes back with OpenCV's `cv2.QRCodeDetector`
