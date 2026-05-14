"""
============================================================
  N-Queens Problem Solver
  Codveda Technologies – Python Development Internship
  Intern  : Hagai John Mkawe  |  ID: CV/A1/69165
  Task    : Level 1 – Task 3
  Method  : Backtracking with constraint checking
============================================================
"""


def create_board(n: int) -> list[list[int]]:
    """Create an N×N chessboard initialised to 0 (empty)."""
    return [[0] * n for _ in range(n)]


def print_board(board: list[list[int]], n: int, solution_num: int = 1) -> None:
    """Pretty-print the chessboard. Q = queen, . = empty cell."""
    print(f"\n  Solution {solution_num}:")
    print("  +" + "---+" * n)
    for row in board:
        row_str = "  |"
        for cell in row:
            row_str += " Q |" if cell == 1 else " . |"
        print(row_str)
        print("  +" + "---+" * n)


def is_safe(board: list[list[int]], row: int, col: int, n: int) -> bool:
    """
    Check whether placing a queen at (row, col) is safe.

    Three checks:
      1. Same column   – scan rows above in same column
      2. Upper-left diagonal
      3. Upper-right diagonal
    (Rows below are not yet placed, so no need to check them.)
    """
    # 1. Check column above
    for i in range(row):
        if board[i][col] == 1:
            return False

    # 2. Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # 3. Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_n_queens(
    board: list[list[int]],
    row: int,
    n: int,
    solutions: list[list[list[int]]],
    limit: int = 10,
) -> None:
    """
    Recursive backtracking solver.

    Places queens row by row. At each row, tries every column:
      - If safe  → place queen, recurse to next row.
      - If stuck → backtrack (remove queen, try next column).
    When all N rows are filled → a valid solution is recorded.
    """
    if row == n:
        # Deep-copy the board so we capture the current state
        solutions.append([r[:] for r in board])
        return

    if len(solutions) >= limit:
        return

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1                          # place queen
            solve_n_queens(board, row + 1, n, solutions, limit)
            board[row][col] = 0                          # backtrack


def count_solutions(n: int) -> int:
    """Return the total number of solutions for N-Queens on an N×N board."""
    board = create_board(n)
    solutions: list = []
    solve_n_queens(board, 0, n, solutions, limit=10_000)
    return len(solutions)


def board_to_positions(board: list[list[int]], n: int) -> list[int]:
    """Return a list of column positions: positions[row] = queen_column."""
    return [row.index(1) for row in board]


# ═══════════════════════════════════════════════════════════
#  INTERACTIVE MENU
# ═══════════════════════════════════════════════════════════

BANNER = """
╔══════════════════════════════════════════════════════╗
║            N-QUEENS PROBLEM SOLVER                   ║
║        Codveda Technologies  –  Python Intern        ║
║        Hagai John Mkawe  |  ID: CV/A1/69165          ║
╚══════════════════════════════════════════════════════╝
"""

MENU = """
  ┌──────────────────────────────────────────────┐
  │  1. Solve N-Queens (show first solution)      │
  │  2. Solve N-Queens (show all solutions)       │
  │  3. Count total solutions for N               │
  │  4. Exit                                      │
  └──────────────────────────────────────────────┘
"""


def get_n() -> int:
    while True:
        try:
            n = int(input("  Enter board size N (4–12 recommended): ").strip())
            if n < 1:
                print("  [!] N must be at least 1.")
            elif n > 15:
                print("  [!] N > 15 may take a long time. Continue? (y/n): ", end="")
                if input().strip().lower() != "y":
                    continue
                return n
            else:
                return n
        except ValueError:
            print("  [!] Please enter a valid integer.")


def main() -> None:
    print(BANNER)

    while True:
        print(MENU)
        choice = input("  Select an option (1-4): ").strip()

        if choice == "1":
            n = get_n()
            board = create_board(n)
            solutions: list = []
            solve_n_queens(board, 0, n, solutions, limit=1)
            if solutions:
                print_board(solutions[0], n, solution_num=1)
                print(f"\n  Queen positions (col per row): {board_to_positions(solutions[0], n)}")
            else:
                print(f"\n  No solution exists for N={n}.")

        elif choice == "2":
            n = get_n()
            limit = 10
            if n <= 8:
                limit = 10_000   # show all for small boards
            board = create_board(n)
            solutions = []
            solve_n_queens(board, 0, n, solutions, limit=limit)
            total = len(solutions)
            show = min(total, 5)
            for idx in range(show):
                print_board(solutions[idx], n, solution_num=idx + 1)
            if total > show:
                print(f"\n  ... and {total - show} more solutions (showing first {show}).")
            print(f"\n  Total solutions found: {total}")

        elif choice == "3":
            n = get_n()
            print(f"\n  Counting all solutions for N={n}…")
            total = count_solutions(n)
            print(f"  Total solutions for {n}-Queens: {total}")

        elif choice == "4":
            print("\n  Goodbye! 👋\n")
            break

        else:
            print("  [!] Invalid choice – please enter 1 to 4.")


if __name__ == "__main__":
    main()