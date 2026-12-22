# Rock Paper Scissor Game ✊✋✌️

Play Rock, Paper, Scissors against the computer in the terminal. There are two versions:

| Script | What it does |
|---|---|
| `rock_paper_scissor_game.py` | Play as many rounds as you like; scores are shown when you type `End` |
| `main.py` | A single quick round using the letters `r`, `p` and `s` |

## 📌 What you'll learn
- Random choices with `random.choice()` and `random.randint()`
- Comparing choices with nested `if` / `elif`
- Keeping score with variables
- Validating user input

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Rock Paper Scissor Game"
python rock_paper_scissor_game.py
```
or, for a single round: `python main.py`

## 📌 Example
```
Enter your choice (Rock/Paper/Scissor, or End to quit) rock
You won... Rock smashes Scissor
Enter your choice (Rock/Paper/Scissor, or End to quit) paper
Its tie now...
Enter your choice (Rock/Paper/Scissor, or End to quit) end
The final scores are
CPU Score 0
Player Score 1
```

## 📌 How it works
- The computer picks randomly from `["Rock", "Paper", "Scissor"]`.
- Your answer is capitalised, so `rock`, `ROCK` and `Rock` all work (`scissors` is accepted too).
- The rules: Rock smashes Scissor, Paper covers Rock, Scissor cuts Paper. The winner's score goes up by 1.
- An invalid choice asks again instead of counting as a round.

## 📌 Ideas to extend
- Add "Lizard" and "Spock" (Rock Paper Scissors Lizard Spock)
- Play "best of 5" and announce the overall winner
- Store the rules in a dictionary instead of nested `if` statements
