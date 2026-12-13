"""8-puzzle solver using A* search and Manhattan distance."""

import heapq


GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def manhattan(state):
    """Sum of each numbered tile's Manhattan distance from its goal cell."""
    distance = 0
    for index, tile in enumerate(state):
        if tile == 0:
            continue
        goal_index = tile - 1
        row, col = divmod(index, 3)
        goal_row, goal_col = divmod(goal_index, 3)
        distance += abs(row - goal_row) + abs(col - goal_col)
    return distance


def is_solvable(state):
    """For a 3x3 board, a state is solvable iff inversion count is even."""
    tiles = [x for x in state if x != 0]
    inversions = sum(
        tiles[i] > tiles[j]
        for i in range(len(tiles))
        for j in range(i + 1, len(tiles))
    )
    return inversions % 2 == 0


def neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            other = nr * 3 + nc
            new_state = list(state)
            new_state[zero], new_state[other] = new_state[other], new_state[zero]
            yield tuple(new_state)


def a_star(start):
    """Return a list of states from start to goal, or None if unsolvable."""
    if not is_solvable(start):
        return None

    frontier = [(manhattan(start), 0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}

    while frontier:
        _, cost, current = heapq.heappop(frontier)
        if current == GOAL:
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]
            return list(reversed(path))

        if cost != cost_so_far[current]:
            continue

        for nxt in neighbors(current):
            new_cost = cost + 1
            if nxt not in cost_so_far or new_cost < cost_so_far[nxt]:
                cost_so_far[nxt] = new_cost
                came_from[nxt] = current
                priority = new_cost + manhattan(nxt)
                heapq.heappush(frontier, (priority, new_cost, nxt))
    return None


def print_state(state):
    for i in range(0, 9, 3):
        print(" ".join("_" if x == 0 else str(x) for x in state[i:i + 3]))
    print()


def main():
    print("Enter the initial board row-wise (use 0 for the blank).")
    try:
        values = [int(x) for x in input("Enter 9 numbers separated by spaces: ").split()]
    except ValueError:
        print("Invalid input: enter integers only.")
        return

    if len(values) != 9 or set(values) != set(range(9)):
        print("Invalid board: enter each number from 0 to 8 exactly once.")
        return

    start = tuple(values)
    path = a_star(start)
    if path is None:
        print("This puzzle is not solvable.")
        return

    print(f"Solution found in {len(path) - 1} moves:")
    for step, state in enumerate(path):
        print(f"Step {step}:")
        print_state(state)


if __name__ == "__main__":
    main()
