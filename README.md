# Artificial Intelligence Assignment

## Student Details

- **Name:** Homagni Choudhury
- **Enrollment No.:** 2481102409
- **Semester:** 5th
- **Branch:** Computer Science and Engineering (CSE)

## Problems Implemented

### 1. Tic-Tac-Toe — `tic_tac_toe.py`

A human plays as **X** against the computer (**O**) on a 3 × 3 board. The computer checks possible future moves and selects an optimal move. The game ends when a player gets three marks in a row, column, or diagonal, or when the board is full.

**AI principle used: Minimax (adversarial search).**  
Minimax explores the game tree. The AI maximizes the score while assuming the human opponent chooses moves that minimize it. Terminal states are scored as win, loss, or draw. This implementation plays optimally and cannot be forced to lose.

**Run:**
```bash
python tic_tac_toe.py
```

### 2. 8-Puzzle — `eight_puzzle.py`

The 8-puzzle consists of eight numbered tiles and one blank space on a 3 × 3 board. The program accepts an initial arrangement and finds a sequence of legal moves that reaches the goal arrangement:

```
1 2 3
4 5 6
7 8 _
```

**AI principle used: A* informed search.**  
A* evaluates a state using **f(n) = g(n) + h(n)**, where:
- **g(n):** Cost so far (number of moves).
- **h(n):** Heuristic estimate of remaining moves, calculated using Manhattan distance.

Manhattan distance is admissible for this puzzle, so A* finds an optimal shortest solution when one exists. An inversion-count check rejects unsolvable starting arrangements before search.

**Run:**
```bash
python eight_puzzle.py
```

Enter the nine values from 0 to 8, separated by spaces. Use **0** for the blank tile.

### 3. N-Queens — `n_queens.py`

The N-Queens problem places N queens on an N × N chessboard so that no two queens attack each other. Therefore, no two queens may share a row, column, or diagonal. The program finds and counts all valid arrangements.

**AI principle used: Backtracking / constraint satisfaction.**  
The algorithm places one queen per row and checks constraints before proceeding. If a position conflicts with an existing queen, it is rejected. When a row has no valid position, the algorithm backtracks to the previous row and tries another column. Sets track occupied columns and diagonals for efficient conflict checking.

**Run:**
```bash
python n_queens.py
```

Enter a positive integer for N. The program prints the total number of solutions and the first solution board.

## Requirements

- Python 3.8 or later
- No external libraries required

## Run the Programs

Open a terminal in this repository and run any program using the commands shown above. Each program is independent and can be executed separately.

---
**Artificial Intelligence Assignment | 5th Semester | CSE**
