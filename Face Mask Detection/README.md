# Face Mask Detection 😷

Real-time face mask detection with your webcam. **OpenCV** finds faces in each video frame, and a **TensorFlow/Keras** model decides whether each face is wearing a mask. Faces get a green "Mask" box or a red "No Mask" box with a confidence score.

## 📌 What you'll learn
- Reading webcam frames with `cv2.VideoCapture`
- Face detection with a Haar cascade (`haarcascade_frontalface_alt2.xml`, included with OpenCV)
- Preparing images for a MobileNetV2 model and running predictions
- Drawing boxes and labels on video frames

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `opencv-python` 4.x, `tensorflow` and `numpy`)
- A webcam
- A trained model file named **`mask_recog1.h5`** in this folder (see below)

> OpenCV 5 removed the Haar cascade classifier, so `requirements.txt` pins OpenCV to version 4.

## 📌 The model file
The trained model isn't included in this repository. You need a Keras model that:
- is based on **MobileNetV2** with **224×224** RGB input, and
- outputs two probabilities: `[mask, without_mask]`.

You can train one yourself with a face-mask image dataset (search "face mask dataset" on [Kaggle](https://www.kaggle.com/datasets)) and Keras' `MobileNetV2` transfer learning, then save it with `model.save("mask_recog1.h5")`. If the file is missing, the script stops with a message explaining this.

## 📌 How to run
```bash
cd "Face Mask Detection"
pip install -r requirements.txt
python "Face Mask Detection using openCV.py"
```
Press **`q`** in the video window to quit.

## 📌 How it works
1. Each webcam frame is converted to grayscale, and the Haar cascade returns the position of every face.
2. Each face is cropped, converted to RGB, resized to 224×224 and preprocessed for MobileNetV2.
3. The model predicts `mask` and `without_mask`; the larger value decides the label and box colour.

## 📌 Ideas to extend
- Use OpenCV's DNN face detector for better accuracy at different angles
- Count how many people are and aren't wearing masks
