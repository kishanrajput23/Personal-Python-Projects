# Shiv Ling 🕉️

A turtle graphics script that draws a Shiva Linga with *Tripundra* (three white lines) and a red dot, along with the text "हर हर महादेव".

![Shiv Ling drawn with turtle](https://user-images.githubusercontent.com/70385488/161377901-843af4ff-9a08-4bf9-80d3-058732f18fef.png)

## 📌 What you'll learn
- Drawing rounded rectangles with `turtle` (straight lines plus quarter circles)
- Filling shapes with colour
- Writing text (including Hindi) on the canvas with `turtle.write()`

## 📌 Requirements
- Python 3.10+ (standard library only)
- Linux only: Tkinter may need `sudo apt install python3-tk`

## 📌 How to run
```bash
cd "Shiv Ling"
python mahadev.py
```

## 📌 How it works
`round_rectangle()` draws a rectangle with rounded corners: it moves forward along each side and turns with `turtle.circle(cornersize, 90)` at every corner. It's used for both the Linga and its base. The script then draws the white lines and red dot and writes the text.

> The text uses the "Bradley Hand ITC" font; if it isn't installed, your system's default font is used instead.

## 📌 Ideas to extend
- Add a snake or a crescent moon
- Draw the Linga in a different colour scheme
