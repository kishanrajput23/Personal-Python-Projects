# Dice Rolling Simulator 🎲

A desktop dice app built with **Tkinter**. Click **Roll the Dice** and a random dice face image appears.

## 📌 What you'll learn
- Building a simple GUI window with Tkinter (labels, buttons, images)
- Showing images in Tkinter with **Pillow** (`ImageTk.PhotoImage`)
- Event handling: running a function when a button is clicked
- Building file paths that work from any folder with `os.path`

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `pillow`)
- Linux only: Tkinter may need `sudo apt install python3-tk`

## 📌 How to run
```bash
cd "Dice Rolling Simulator"
pip install -r requirements.txt
python "Data flair dice.py"
```

## 📌 How it works
1. The six dice faces are the images `die1.PNG` … `die6.PNG` in this folder. The script builds their full paths from its own location, so it works no matter which folder you run it from.
2. `random.choice(dice)` picks one face, and Pillow loads it for Tkinter.
3. Clicking the button calls `rolling_dice()`, which picks a new face and updates the label. The script keeps a reference to the image (`label1.image = image1`), otherwise Python would delete it and the picture would disappear.

## 📌 Ideas to extend
- Roll two dice and show the total
- Add a short "rolling" animation before showing the result

## 📌 Credits
Based on the DataFlair "Roll the Dice" Python tutorial.
