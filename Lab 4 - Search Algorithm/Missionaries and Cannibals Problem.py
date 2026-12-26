from collections import deque

# State 
start = (3, 3, 0)
goal = (0, 0, 1)

moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]


def is_valid(m, c):
    # Right bank counts
    mr = 3 - m
    cr = 3 - c

    # Counts must stay between 0 and 3
    if m < 0 or c < 0 or mr < 0 or cr < 0:
        return False

    # Missionaries cannot be outnumbered if any are present
    if (m > 0 and c > m) or (mr > 0 and cr > mr):
        return False

    return True


def successor(state):
    m, c, boat = state
    next_states = []

    for dm, dc in moves:
        if boat == 0:
            new_state = (m - dm, c - dc, 1)
        else:
            new_state = (m + dm, c + dc, 0)

        if is_valid(new_state[0], new_state[1]):
            next_states.append(new_state)

    return next_states


def bfs():
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for next_state in successor(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [next_state]))

    return None


solution = bfs()

if solution:
    print(f"{'Step':<6} {'Left Bank':<14} {'Right Bank':<14} {'Boat'}")
    print("-" * 44)
    for i, (m, c, boat) in enumerate(solution):
        boat_side = "Left" if boat == 0 else "Right"
        print(f"{i:<6} M={m}, C={c:<8} M={3-m}, C={3-c:<8} {boat_side}")
    print("-" * 44)
    print("Total moves:", len(solution) - 1)
else:
    print("No solution found.")
