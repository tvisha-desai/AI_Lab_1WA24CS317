
import heapq

# Heuristic function
def heuristic(state, goal, choice):
    h = 0

    for i in range(9):
        if state[i] == 0:
            continue

        pos = goal.index(state[i])

        if choice == 1:
            # Tiles Out of Place
            if i != pos:
                h += 1

        else:
            # Manhattan Distance
            h += abs(i // 3 - pos // 3)
            h += abs(i % 3 - pos % 3)

    return h


# Display puzzle
def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


# A* Algorithm
def astar(start, goal, choice):

    pq = []
    heapq.heappush(pq, (heuristic(start, goal, choice), 0, start))

    parent = {start: None}
    cost = {start: 0}

    while pq:

        f, g, current = heapq.heappop(pq)

        if g != cost[current]:
            continue

        if current == goal:

            path = []
            temp = current

            while temp is not None:
                path.append(temp)
                temp = parent[temp]

            path.reverse()

            print("\nSolution Path:")

            for state in path:
                display(state)

            print("Total moves:", len(path) - 1)
            return

        blank = current.index(0)

        moves = [-3, 3, -1, 1]

        for move in moves:

            new_pos = blank + move

            if new_pos < 0 or new_pos >= 9:
                continue

            if move == -1 and blank % 3 == 0:
                continue

            if move == 1 and blank % 3 == 2:
                continue

            new_state = list(current)

            new_state[blank], new_state[new_pos] = (
                new_state[new_pos], new_state[blank]
            )

            new_state = tuple(new_state)

            new_g = g + 1

            if new_state not in cost or new_g < cost[new_state]:

                cost[new_state] = new_g
                parent[new_state] = current

                h = heuristic(new_state, goal, choice)
                new_f = new_g + h

                heapq.heappush(pq, (new_f, new_g, new_state))

    print("No solution found!")


# Main Program

print("Enter Initial State (9 numbers):")
start = tuple(map(int, input().split()))

print("Enter Goal State (9 numbers):")
goal = tuple(map(int, input().split()))

if (len(start) != 9 or len(goal) != 9 or
    sorted(start) != list(range(9)) or
    sorted(goal) != list(range(9))):
    print("Invalid puzzle input!")

else:

    print("\nChoose Heuristic:")
    print("1. Tiles Out of Place")
    print("2. Manhattan Distance")

    choice = int(input("Enter choice: "))

    if choice == 1 or choice == 2:
        astar(start, goal, choice)
    else:
        print("Invalid choice!")
