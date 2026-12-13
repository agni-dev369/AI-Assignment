"""Tic-Tac-Toe: Human vs computer using the Minimax algorithm."""

HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    print()
    for row in range(3):
        print(" " + " | ".join(board[row * 3:(row + 1) * 3]))
        if row < 2:
            print("---+---+---")
    print()


def winner(board):
    lines = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    )
    for a, b, c in lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def minimax(board, is_ai_turn, depth=0):
    """Return a score for the current position; AI maximizes, human minimizes."""
    result = winner(board)
    if result == AI:
        return 10 - depth
    if result == HUMAN:
        return depth - 10
    if EMPTY not in board:
        return 0

    if is_ai_turn:
        best = -float("inf")
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                best = max(best, minimax(board, False, depth + 1))
                board[i] = EMPTY
        return best

    best = float("inf")
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = HUMAN
            best = min(best, minimax(board, True, depth + 1))
            board[i] = EMPTY
    return best


def best_move(board):
    best_score = -float("inf")
    move = None
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False, 1)
            board[i] = EMPTY
            if score > best_score:
                best_score, move = score, i
    return move


def main():
    board = [str(i + 1) for i in range(9)]
    board = [EMPTY] * 9
    print("Tic-Tac-Toe | You are X, computer is O")
    while True:
        print_board([str(i + 1) if cell == EMPTY else cell
                     for i, cell in enumerate(board)])
        try:
            move = int(input("Choose a cell (1-9): ")) - 1
            if move not in range(9) or board[move] != EMPTY:
                print("Invalid or occupied cell. Try again.")
                continue
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue

        board[move] = HUMAN
        if winner(board) == HUMAN:
            print_board(board)
            print("You win!")
            break
        if EMPTY not in board:
            print_board(board)
            print("It's a draw!")
            break

        move = best_move(board)
        board[move] = AI
        print(f"Computer chooses cell {move + 1}.")
        if winner(board) == AI:
            print_board(board)
            print("Computer wins!")
            break
        if EMPTY not in board:
            print_board(board)
            print("It's a draw!")
            break


if __name__ == "__main__":
    main()
