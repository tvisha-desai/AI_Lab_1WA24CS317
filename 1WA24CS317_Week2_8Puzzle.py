
# 8 Puzzle Problem using DFS and IDDFS

# Function to display the puzzle
def display(state):
    for i in range(0, 9, 3):
        print(state[i], state[i+1], state[i+2])
    print()


# Function to generate possible moves
def get_neighbors(state):
    neighbors = []

    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_pos = new_row * 3 + new_col

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# Check whether puzzle is solvable
def is_solvable(state):
    arr = [x for x in state if x != 0]
    inversions = 0

    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inversions += 1

    return inversions % 2 == 0


# Depth First Search
def dfs(start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        state, path = stack.pop()

        if state == goal:
            return path

        if state not in visited:
            visited.add(state)

            for neighbor in get_neighbors(state):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))

    return None


# Depth Limited Search for IDDFS
def dls(state, goal, depth, path, visited):
    if state == goal:
        return path

    if depth == 0:
        return None

    visited.add(state)

    for neighbor in get_neighbors(state):
        if neighbor not in visited:
            result = dls(
                neighbor, goal, depth - 1,
                path + [neighbor], visited
            )

            if result is not None:
                return result

    return None


# Iterative Deepening DFS
def iddfs(start, goal, max_depth):
    for depth in range(max_depth + 1):
        visited = set()

        result = dls(start, goal, depth, [start], visited)

        if result is not None:
            return result

    return None


# Main program
print("8 PUZZLE PROBLEM")
print("Enter 0 for blank space")

print("\nEnter Initial State (3 x 3):")
initial = []

for i in range(9):
    initial.append(int(input()))

print("\nEnter Goal State (3 x 3):")
goal = []

for i in range(9):
    goal.append(int(input()))

initial = tuple(initial)
goal = tuple(goal)

# Validate input
if sorted(initial) != list(range(9)) or sorted(goal) != list(range(9)):
    print("Invalid input! Enter numbers from 0 to 8 exactly once.")

elif not is_solvable(initial) or not is_solvable(goal):
    print("Puzzle is not solvable.")

else:
    print("\nChoose Search Algorithm:")
    print("1. Depth First Search (DFS)")
    print("2. Iterative Deepening DFS (IDDFS)")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        solution = dfs(initial, goal)

    elif choice == 2:
        max_depth = int(input("Enter maximum depth: "))
        solution = iddfs(initial, goal, max_depth)

    else:
        print("Invalid choice!")
        solution = None

    if solution:
        print("\nSolution Found!")
        print("Number of moves:", len(solution) - 1)

        for step, state in enumerate(solution):
            print("Step", step)
            display(state)

    elif choice in [1, 2]:
        print("No solution found within the search limit.")
