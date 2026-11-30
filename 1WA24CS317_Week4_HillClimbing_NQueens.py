
import random

# Count the number of conflicts
def calculate_conflicts(board, n):
    conflicts = 0

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Generate a random board
def random_board(n):
    return [random.randint(0, n - 1) for _ in range(n)]


# Hill Climbing Algorithm
def hill_climbing(n):
    max_restarts = 1000

    for restart in range(max_restarts):

        board = random_board(n)

        while True:
            current_conflicts = calculate_conflicts(board, n)

            # Goal test
            if current_conflicts == 0:
                return board, current_conflicts

            best_conflicts = current_conflicts
            best_neighbors = []

            # Generate neighboring states
            for col in range(n):
                for row in range(n):

                    if row != board[col]:
                        neighbor = board.copy()
                        neighbor[col] = row

                        conflicts = calculate_conflicts(neighbor, n)

                        if conflicts < best_conflicts:
                            best_conflicts = conflicts
                            best_neighbors = [neighbor]

                        elif conflicts == best_conflicts and conflicts < current_conflicts:
                            best_neighbors.append(neighbor)

            # Select the best neighbor
            if best_neighbors:
                board = random.choice(best_neighbors)

            else:
                # Local minimum: restart
                break

    return None, -1


# Display chessboard
def display_board(board, n):
    for row in range(n):
        for col in range(n):
            if board[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


# Main program
n = int(input("Enter the number of queens (N): "))

if n < 1:
    print("Invalid input")

elif n == 2 or n == 3:
    print("No solution exists for this N")

else:
    solution, conflicts = hill_climbing(n)

    if solution is not None:
        print("\nSolution found!")
        print("Queen positions:", solution)
        print("Number of conflicts:", conflicts)
        print("\nChessboard:")
        display_board(solution, n)

    else:
        print("Solution not found within the restart limit.")
