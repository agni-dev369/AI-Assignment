"""N-Queens solver using recursive backtracking."""

def solve_n_queens(n):
    """Return all solutions; each solution maps row -> column."""
    if n < 1:
        raise ValueError("N must be at least 1.")

    solutions = []
    queen_columns = []
    used_columns = set()
    used_diag1 = set()  # row - column
    used_diag2 = set()  # row + column

    def backtrack(row):
        if row == n:
            solutions.append(queen_columns.copy())
            return

        for col in range(n):
            if (col in used_columns or
                    row - col in used_diag1 or
                    row + col in used_diag2):
                continue

            queen_columns.append(col)
            used_columns.add(col)
            used_diag1.add(row - col)
            used_diag2.add(row + col)

            backtrack(row + 1)

            queen_columns.pop()
            used_columns.remove(col)
            used_diag1.remove(row - col)
            used_diag2.remove(row + col)

    backtrack(0)
    return solutions


def print_board(solution):
    n = len(solution)
    for row in range(n):
        print(" ".join("Q" if solution[row] == col else "."
                       for col in range(n)))
    print()


def main():
    try:
        n = int(input("Enter the value of N: "))
        if n < 1:
            raise ValueError
    except ValueError:
        print("Please enter a positive integer.")
        return

    solutions = solve_n_queens(n)
    print(f"Total solutions for N = {n}: {len(solutions)}")
    if solutions:
        print("First solution:")
        print_board(solutions[0])
        print("All solutions are stored and can be displayed by iterating over the list.")


if __name__ == "__main__":
    main()
