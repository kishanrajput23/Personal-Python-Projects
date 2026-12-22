# Dice Simulator 🎲

A terminal dice: every time you answer `y`, it rolls a six-sided die and draws the face with text characters. (For a version with a window and images, see [Dice Rolling Simulator](../Dice%20Rolling%20Simulator/).)

## 📌 What you'll learn
- Random numbers with `random.randint(1, 6)`
- `while` loops that repeat until the user says stop
- Drawing simple pictures with `print()`

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Dice Simulator"
python Dice_Simulator.py
```

## 📌 Example
```
Do you want to roll the dice? (y/n) y
 ---------
| 0     0 |
|    0    |
| 0     0 |
 ---------
Do you want to roll the dice again? (y/n) n
```

## 📌 How it works
- The answer is converted to lowercase, so `y`, `Y`, `yes` and `YES` all roll the die.
- `random.randint(1, 6)` picks the number, and a matching `if` block prints that face.

## 📌 Ideas to extend
- Store the six faces in a dictionary instead of six `if` blocks
- Roll several dice at once and show the total
- Count how often each number appears over 1000 rolls
