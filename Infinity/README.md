# Infinity ♾️

A turtle graphics script that draws an infinity symbol made of red circles on a black background.

![Infinity symbol drawn with turtle](https://user-images.githubusercontent.com/70385488/162743466-a97702c6-93b0-435d-a452-883dd02a28d9.png)

## 📌 What you'll learn
- Drawing with Python's built-in `turtle` module
- Using a loop counter with conditions to change direction part-way through a drawing

## 📌 Requirements
- Python 3.10+ (standard library only)
- Linux only: Tkinter may need `sudo apt install python3-tk`

## 📌 How to run
```bash
cd Infinity
python infinity.py
```
Close the window when you're done.

## 📌 How it works
The turtle draws 150 small circles. Between circles it moves forward and slowly turns: left for the first loop of the symbol (`7 < i < 62`) and right for the second loop (`80 < i < 133`), which creates the ∞ shape.

## 📌 Ideas to extend
- Change the colours on every circle
- Try different turning angles and circle sizes
