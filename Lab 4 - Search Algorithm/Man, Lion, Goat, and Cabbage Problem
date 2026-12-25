from collections import deque

# State = (Man, Lion, Goat, Cabbage) where 0 = Left bank, 1 = Right bank
start = (0, 0, 0, 0)
goal = (1, 1, 1, 1)


def is_safe(state):
    man, lion, goat, cabbage = state

    # Lion cannot be left alone with goat
    if lion == goat and man != lion:
        return False

    # Goat cannot be left alone with cabbage
    if goat == cabbage and man != goat:
        return False

    return True


def successor(state):
    man, lion, goat, cabbage = state
    next_side = 1 - man
    next_states = []

    # Option 1: Man crosses alone
    alone = (next_side, lion, goat, cabbage)
    if is_safe(alone):
        next_states.append((alone, "Man alone"))

    # Option 2: Man takes lion (only if both are on the same side)
    if man == lion:
        with_lion = (next_side, next_side, goat, cabbage)
        if is_safe(with_lion):
            next_states.append((with_lion, "Man + Lion"))

    # Option 3: Man takes goat (only if both are on the same side)
    if man == goat:
        with_goat = (next_side, lion, next_side, cabbage)
        if is_safe(with_goat):
            next_states.append((with_goat, "Man + Goat"))

    # Option 4: Man takes cabbage (only if both are on the same side)
    if man == cabbage:
        with_cabbage = (next_side, lion, goat, next_side)
        if is_safe(with_cabbage):
            next_states.append((with_cabbage, "Man + Cabbage"))

    return next_states


def bfs():
    queue = deque([(start, [(start, "Start")])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for next_state, action in successor(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [(next_state, action)]))

    return None


def side_text(state, side):
    names = ["Man", "Lion", "Goat", "Cabbage"]
    items = [names[i] for i in range(4) if state[i] == side]
    return ", ".join(items) if items else "Empty"


solution = bfs()

if solution:
    print(f"{'Step':<6} {'Move':<16} {'Left Bank':<26} {'Right Bank'}")
    print("-" * 74)
    for i, (state, action) in enumerate(solution):
        left = side_text(state, 0)
        right = side_text(state, 1)
        print(f"{i:<6} {action:<16} {left:<26} {right}")
    print("-" * 74)
    print("Total moves:", len(solution) - 1)
else:
    print("No solution found.")
