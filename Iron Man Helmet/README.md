# Iron Man Helmet 🦾

A turtle graphics script that draws Iron Man's helmet in gold on a dark red background.

![Iron Man helmet drawn with turtle](https://user-images.githubusercontent.com/70385488/159642719-2e5848d4-4acd-4c2f-9467-c599901290b1.png)

## 📌 What you'll learn
- Drawing filled shapes with `turtle` (`begin_fill()` / `end_fill()`)
- Storing shapes as lists of `(x, y)` points
- Reusing one function to draw several pieces

## 📌 Requirements
- Python 3.10+ (standard library only)
- Linux only: Tkinter may need `sudo apt install python3-tk`

## 📌 How to run
```bash
cd "Iron Man Helmet"
python helmet.py
```

## 📌 How it works
The helmet is made of three pieces (top, middle and bottom). Each piece is a list of points for its left and right half. `draw_piece()` moves the turtle to every point in order and fills the shape with gold (`#fab104`).

## 📌 Ideas to extend
- Add the eyes in white or light blue
- Draw Captain America's shield using circles
