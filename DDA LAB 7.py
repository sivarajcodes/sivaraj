# Ex. No. 7
# Solving N-Queens Problem using Backtracking
# CS5303 – DAA Lab

# Function to check whether a queen can be placed
def is_safe(board, row, col):

    # Check all previous rows
    for prev_row in range(row):

        placed = board[prev_row]

        # Check same column
        if placed == col:
            return False

        # Check diagonal
        if abs(prev_row - row) == abs(placed - col):
            return False

    return True


# Function to solve N-Queens problem
def solve_n_queens(n):

    # board[row] = column where queen is placed
    board = [-1] * n

    # Store all solutions
    solutions = []

    # Count backtracking operations
    backtrack_count = [0]

    # Backtracking function
    def backtrack(row):

        # All queens are successfully placed
        if row == n:
            solutions.append(board[:])
            return

        # Try every column
        for col in range(n):

            if is_safe(board, row, col):

                # Place queen
                board[row] = col

                # Move to next row
                backtrack(row + 1)

                # Remove queen (Backtracking)
                board[row] = -1

                # Count backtracking
                backtrack_count[0] += 1

    # Start from first row
    backtrack(0)

    return solutions, backtrack_count[0]


# Function to display chess board
def display_board(solution, n):

    print(" +" + "---+" * n)

    for row in range(n):

        print(" |", end="")

        for col in range(n):

            if solution[row] == col:
                print(" Q |", end="")
            else:
                print(" . |", end="")

        print()
        print(" +" + "---+" * n)


# --------------------------------------------------
# Main Program
# --------------------------------------------------

# Solve N-Queens for N = 4, 6 and 8
for n in [4, 6, 8]:

    solutions, backtracks = solve_n_queens(n)

    print(
        f"N={n}: {len(solutions)} solutions, "
        f"{backtracks} backtracks"
    )

    # Display all solutions only for N=4
    if n == 4:

        print(f"\nAll solutions for {n}-Queens:")

        for i, sol in enumerate(solutions, 1):

            print(f"\nSolution {i}: {sol}")

            display_board(sol, n)