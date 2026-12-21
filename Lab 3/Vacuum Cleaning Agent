#Vacuum Cleaning Agent

import random
# Size of room
x = 10
y = 10

# Assign 0 = No dirt, 1 = Dirt
env = [[random.randint(0, 1)
        for j in range(x)]
       for i in range(y)]

# Display the matrix
print("Initial Room Status:")
for row in env:
    print(row)

# Initialize the position of the agent
vx = random.randint(0, x-1)
vy = random.randint(0, y-1)

print("\nVacuum Cleaner Position:", vx, vy)

# Vacuum cleaning process
room = 1
for i in range(y):
    for j in range(x):

        if env[i][j] == 1:
            print("Room", room, "is Dirty")
            print("Cleaning Room", room)
            env[i][j] = 0

        else:
            print("Room", room, "is already Clean")

        room += 1

# Display the final matrix
print("\nFinal Room Status:")
for row in env:
    print(row)

print("\nAll rooms are Clean!")
