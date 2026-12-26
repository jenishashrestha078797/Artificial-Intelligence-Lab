# Water Jug problem
from collections import deque

xmax = int(input("Enter the value of xmax: "))
ymax = int(input("Enter the value of ymax: "))

x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y: "))
goal = int(input("Enter the goal: "))


def successor(N):
    X, Y = N
    child = []

    # Rule 1: Fill Jug X
    if X < xmax:
        child.append(((xmax, Y), "Fill Jug X"))

    # Rule 2: Fill Jug Y
    if Y < ymax:
        child.append(((X, ymax), "Fill Jug Y"))

    # Rule 3: Empty Jug X
    if X > 0:
        child.append(((0, Y), "Empty Jug X"))

    # Rule 4: Empty Jug Y
    if Y > 0:
        child.append(((X, 0), "Empty Jug Y"))

    # Rule 5: Pour Jug X into Jug Y
    if X > 0 and Y < ymax:
        amount = min(X, ymax - Y)
        child.append(((X - amount, Y + amount), "Pour X into Y"))

    # Rule 6: Pour Jug Y into Jug X
    if Y > 0 and X < xmax:
        amount = min(Y, xmax - X)
        child.append(((X + amount, Y - amount), "Pour Y into X"))

    return child


def bfs(start):
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state[0] == goal or state[1] == goal:
            return path

        for next_state, action in successor(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [(action, next_state)]))

    return None


start = (x, y)
solution = bfs(start)

print("\nWATER JUG PROBLEM")
print("=" * 55)
print(f"{'Step':<6}{'Jug X':<10}{'Jug Y':<10}{'Action'}")
print("-" * 55)
print(f"{0:<6}{x:<10}{y:<10}Initial State")

if solution is not None:
    for i, (action, (sx, sy)) in enumerate(solution, 1):
        print(f"{i:<6}{sx:<10}{sy:<10}{action}")
    print("-" * 55)
    print("Total moves:", len(solution))
else:
    print("No solution found.")
