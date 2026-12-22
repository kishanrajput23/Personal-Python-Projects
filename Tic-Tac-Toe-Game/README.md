# Tic-Tac-Toe Game ❌⭕

The classic two-player Tic-Tac-Toe game in the terminal. Players **X** and **O** take turns, and the game announces the winner or a tie, then offers a rematch.

## 📌 What you'll learn
- Storing a game board in a dictionary
- Functions for repeated tasks (printing the board, announcing the winner)
- Checking all eight winning lines
- Validating moves and restarting a game

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd Tic-Tac-Toe-Game
python Tic-Tac-Toe-Game.py
```

## 📌 How to play
The positions match a computer's number pad:
```
7|8|9
-+-+-
4|5|6
-+-+-
1|2|3
```
Type a number from 1 to 9 to place your mark there.

## 📌 Example
```
X|X|
-+-+-
O|O|
-+-+-
 | |
It's your turn, X. Move to which place (1-9)? 9
X|X|X
-+-+-
O|O|
-+-+-
 | |

Game Over.

 **** X won. ****
Do you want to play again? (y/n)
```

## 📌 How it works
- `theBoard` maps each position (`'1'`–`'9'`) to `' '`, `'X'` or `'O'`.
- After each valid move the game checks the 3 rows, 3 columns and 2 diagonals. If none is complete after 9 moves, it's a tie.
- Typing something other than 1–9, or choosing a taken square, simply asks again.

## 📌 Ideas to extend
- Add a computer player (start with random moves, then try the minimax algorithm)
- Keep a scoreboard across games
