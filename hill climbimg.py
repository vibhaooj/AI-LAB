import random

# Calculate number of conflicts
def conflicts(board):
    n = len(board)
    count = 0

    for i in range(n):
        for j in range(i + 1, n):
            # Same row or same diagonal
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                count += 1

    return count


# Display chessboard
def display(board):
    n = len(board)

    for i in range(n):
        for j in range(n):
            if board[j] == i:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# USER INPUT
n = int(input("Enter number of queens: "))

if n < 1:
    print("Invalid input")
else:

    # Generate random arrangement
    board = list(range(n))
    random.shuffle(board)

    current_conflicts = conflicts(board)

    while current_conflicts != 0:

        best_board = board[:]
        best_conflicts = current_conflicts

        # Check neighbouring states
        for col in range(n):

            original_row = board[col]

            for row in range(n):

                if row != original_row:

                    board[col] = row

                    new_conflicts = conflicts(board)

                    if new_conflicts < best_conflicts:
                        best_conflicts = new_conflicts
                        best_board = board[:]

            board[col] = original_row

        # If better neighbour is found
        if best_conflicts < current_conflicts:
            board = best_board
            current_conflicts = best_conflicts

        else:
            # Random restart
            board = list(range(n))
            random.shuffle(board)
            current_conflicts = conflicts(board)

    print("\nSolution Found!")
    print("Final Arrangement:", board)
    print("Number of Conflicts:", current_conflicts)

    print("\nChessboard:")
    display(board)
