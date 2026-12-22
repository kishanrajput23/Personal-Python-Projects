# Random Number Guessing Game 🎯

The computer picks a secret number between 1 and 100. You keep guessing, and after each guess it tells you whether your number is too low or too high. When you find it, it shows how many tries you needed.

## 📌 What you'll learn
- Random numbers with `random.randint()`
- `while` loops and comparisons
- Counting attempts
- Handling invalid input with `try` / `except`

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Random Number Guessing Game"
python random_no_guessing_game.py
```

## 📌 Example
```
I'm thinking of a number between 1 and 100.
Enter your guess 50
Your number is too low
Try Again
Enter your guess 75
Your number is too high
Try Again
Enter your guess 65
Congratulations you guessed the right number
Kudos to you!!
You took 3 trials for guessing the correct number
```

> 💡 Tip: always guess the middle of the remaining range (binary search) and you'll never need more than 7 tries.

## 📌 Ideas to extend
- Add difficulty levels (1–10, 1–100, 1–1000)
- Limit the number of attempts
- Save the best score to a file
