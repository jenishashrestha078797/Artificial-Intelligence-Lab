# Tower of Hanoi
def hanoi(disks, source, auxiliary, destination):
    if disks == 1:
        print(f"Disk 1: {source} -> {destination}")
        return

    hanoi(disks - 1, source, destination, auxiliary)
    print(f"Disk {disks}: {source} -> {destination}")
    hanoi(disks - 1, auxiliary, source, destination)


disks = 3
initial_stack = list(range(disks, 0, -1))

print("TOWER OF HANOI")
print("-" * 30)
print(f"Disks: {disks}")
print(f"Start  -> A: {initial_stack}  B: []  C: []")
print("\nMoves:")

hanoi(disks, "A", "B", "C")

moves_count = (2 ** disks) - 1
print("-" * 30)
print(f"End    -> A: []  B: []  C: {initial_stack}")
print(f"Total moves: {moves_count}")
