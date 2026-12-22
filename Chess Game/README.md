# Chess Game ♟️

A two-player chess game that runs in the terminal. The board is drawn as text after every move, captured pieces are listed, and each piece only accepts moves that follow its rules.

## 📌 What you'll learn
- Object-oriented programming: `Board`, `Square`, `Piece` and a class for each piece type (`Pawn`, `Rook`, `Knight`, `Bishop`, `Queen`, `King`)
- Inheritance: every piece extends `Piece` and defines its own valid moves
- Representing a game board with lists and coordinates

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Chess Game"
python "Chess Game.py"
```

## 📌 How to play
Type a move as **`from to`** using board coordinates, for example:
```
White's move:e2 e4
Black's move:e7 e5
White's move:g1 f3
```
- Columns are `a`–`h` and rows are `1`–`8`, as shown around the board.
- If a move isn't allowed, the same player is asked again.
- Type `end` to quit.

## 📌 Example board
```
8 |Rook ||Knig ||Bish ||Quee ||King ||Bish ||Knig ||Rook |
7 |Pawn ||Pawn ||Pawn ||Pawn ||  B  ||Pawn ||Pawn ||Pawn |
6 |  W  ||  B  ||  W  ||  B  ||  W  ||  B  ||  W  ||  B  |
5 |  B  ||  W  ||  B  ||  W  ||Pawn ||  W  ||  B  ||  W  |
4 |  W  ||  B  ||  W  ||  B  ||Pawn ||  B  ||  W  ||  B  |
...
     A      B      C      D      E      F      G      H
```
Empty squares show their colour: `W` (white) or `B` (black).

## 📌 Limitations
This is a learning project, so some chess rules aren't implemented: castling, en passant, pawn promotion, and checkmate/stalemate detection.

## 📌 Ideas to extend
- Implement the missing rules above
- Add a simple computer opponent that picks a random valid move
- Draw the board with `pygame` or Tkinter
