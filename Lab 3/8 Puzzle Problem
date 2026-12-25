# 8 puzzle 
from collections import deque

N = 3  # 3x3 board -> 8-puzzle (0 = blank)

# State representation (initial and goal states)
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Goal test
def is_goal(state, target=goal):
    return state == target


# Successor
def successor(state, n=N):
    zero = state.index(0)
    r, c = divmod(zero, n)
    moves = [(-1, 0, "UP"), (1, 0, "DOWN"), (0, -1, "LEFT"), (0, 1, "RIGHT")]

    children = []
    for dr, dc, action in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n:
            new_pos = nr * n + nc
            board = list(state)
            board[zero], board[new_pos] = board[new_pos], board[zero]
            children.append((tuple(board), action))
    return children


# Search algorithm 
def solve_puzzle(initial=start, target=goal, n=N):
    queue = deque([(initial, [(initial, "START", "Initial state")])])
    visited = {initial}

    while queue:
        state, trace = queue.popleft()

        if is_goal(state, target):
            return trace

        for new_state, action in successor(state, n):
            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, trace + [(new_state, action, "Move blank " + action)]))

    return None


def print_solution(trace, n=N):
    print("=" * 50)
    print(f"              {n * n - 1} PUZZLE SOLVER")
    print("=" * 50)

    for step, (state, rule, action) in enumerate(trace):
        print(f"\nSTEP {step} | {rule}")
        print("-" * 25)
        for i in range(0, n * n, n):
            print(" ".join("_" if x == 0 else str(x) for x in state[i:i + n]))
        print("Action:", action)

    print("\n" + "=" * 50)
    print("Total steps:", len(trace) - 1)
    print("Goal state reached successfully!")
    print("=" * 50)


solution = solve_puzzle()
if solution:
    print_solution(solution)
else:
    print("No solution found.")
