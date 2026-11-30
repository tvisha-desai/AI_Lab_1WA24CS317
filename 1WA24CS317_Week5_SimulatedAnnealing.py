
import random
import math

# Calculate number of attacking queen pairs
def calculate_conflicts(board):
    conflicts = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Display chessboard
def display_board(board):
    for row in range(8):
        for col in range(8):
            if board[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


# Simulated Annealing Algorithm
def simulated_annealing(initial_temp, cooling_factor, max_attempts):

    # Generate random initial board
    board = [random.randint(0, 7) for _ in range(8)]

    current_cost = calculate_conflicts(board)

    best_board = board[:]
    best_cost = current_cost

    temperature = initial_temp
    attempts = 0

    while temperature > 0.001 and attempts < max_attempts:

        if current_cost == 0:
            break

        # Generate neighboring board
        new_board = board[:]

        col = random.randint(0, 7)
        new_row = random.randint(0, 7)

        while new_row == new_board[col]:
            new_row = random.randint(0, 7)

        new_board[col] = new_row

        # Calculate new conflicts
        new_cost = calculate_conflicts(new_board)

        delta = new_cost - current_cost

        # Decide whether to accept the new board
        if delta <= 0:
            board = new_board
            current_cost = new_cost

        else:
            probability = math.exp(-delta / temperature)

            if random.random() < probability:
                board = new_board
                current_cost = new_cost

        # Update best solution
        if current_cost < best_cost:
            best_board = board[:]
            best_cost = current_cost

        # Reduce temperature
        temperature = temperature * cooling_factor

        attempts += 1

    print("\nFinal Result:")

    if best_cost == 0:
        print("Solution Found!")
    else:
        print("Solution not found within maximum attempts.")

    print("Number of conflicts:", best_cost)
    print("Number of attempts:", attempts)

    print("\nBest Chessboard Arrangement:")
    display_board(best_board)


# Main Menu
while True:

    print("\n--- SIMULATED ANNEALING: 8 QUEENS ---")
    print("1. Run with default values")
    print("2. Run with user-defined values")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            initial_temp = 100
            cooling_factor = 0.95
            max_attempts = 10000

            simulated_annealing(
                initial_temp,
                cooling_factor,
                max_attempts
            )

        case 2:
            initial_temp = float(input("Enter initial temperature: "))
            cooling_factor = float(input("Enter cooling factor (0 to 1): "))
            max_attempts = int(input("Enter maximum attempts: "))

            if initial_temp <= 0 or not (0 < cooling_factor < 1) or max_attempts <= 0:
                print("Invalid input! Please enter valid values.")
            else:
                simulated_annealing(
                    initial_temp,
                    cooling_factor,
                    max_attempts
                )

        case 3:
            print("Exiting program...")
            break

        case _:
            print("Invalid choice! Try again.")
