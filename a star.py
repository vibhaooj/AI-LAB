# 8 Puzzle using A* Algorithm

import heapq

def heuristic(state, goal):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_pos = goal.index(state[i])

            r1, c1 = divmod(i, 3)
            r2, c2 = divmod(goal_pos, 3)

            distance += abs(r1 - r2) + abs(c1 - c2)

    return distance


def get_moves(state):
    moves = []
    blank = state.index(0)

    row, col = divmod(blank, 3)

    directions = [
        (-1, 0), # Up
        (1, 0), # Down
        (0, -1), # Left
        (0, 1) # Right
    ]

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col

            new_state = list(state)
            new_state[blank], new_state[new_blank] = \
                new_state[new_blank], new_state[blank]

            moves.append(tuple(new_state))

    return moves


def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i], state[i + 1], state[i + 2])
    print()


def a_star(start, goal):

    priority_queue = []

    h = heuristic(start, goal)

    heapq.heappush(priority_queue, (h, 0, start, [start]))

    visited = set()

    while priority_queue:

        f, g, current, path = heapq.heappop(priority_queue)

        if current == goal:
            return path

        if current in visited:
            continue

        visited.add(current)

        for next_state in get_moves(current):

            if next_state not in visited:

                new_g = g + 1
                new_h = heuristic(next_state, goal)
                new_f = new_g + new_h

                heapq.heappush(
                    priority_queue,
                    (new_f, new_g, next_state, path + [next_state])
                )

    return None


# USER INPUT

print("Enter the initial state")
print("Enter 0 for blank space")

start = tuple(map(int, input(
    "Enter 9 numbers separated by space: "
).split()))

print("\nEnter the goal state")

goal = tuple(map(int, input(
    "Enter 9 numbers separated by space: "
).split()))

# Check input
if len(start) != 9 or len(goal) != 9:
    print("Please enter exactly 9 numbers.")
else:

    solution = a_star(start, goal)

    if solution:
        print("\nSolution found!")
        print("Number of moves:", len(solution) - 1)

        for i, state in enumerate(solution):
            print("Step", i)
            print_puzzle(state)

    else:
        print("No solution found.")
