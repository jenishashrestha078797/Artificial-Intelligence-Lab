# Lab 2-Vacuum Cleaning Agent

## Theory
A Vacuum Cleaning Agent is a simple example of an Artificial Intelligence (AI) agent that is used to clean dirty rooms automatically. It observes the condition of the room and performs actions based on whether the room is clean or dirty.

The vacuum cleaning agent operates in a room where each location can be either clean or dirty. In this program, a 10×10 room is created using a two-dimensional matrix.
- 0 represents a clean room.
- 1 represents a dirty room.
  
The agent checks each location in the room. If a location is dirty, the agent cleans it by changing its value from 1 to 0. If the location is already clean, no cleaning action is required.

The process continues until all locations have been checked and cleaned.
## Working
The vacuum cleaning agent works through the following steps:
1. First, a 10×10 room is created.
2. Each location is randomly assigned either 0 or 1.
3. The initial condition of the room is displayed.
4. The vacuum cleaner's initial position is randomly generated.
5. The agent checks each location of the room.
6. If the location contains 1, it identifies the location as dirty and cleans it by changing 1 to 0.
7. If the location contains 0, it identifies the location as already clean.
8. Finally, the updated room condition is displayed.

### Output
Initial Room Status:
[1, 0, 1, 1, 1, 0, 1, 0, 0, 0]
[0, 1, 1, 0, 0, 0, 0, 1, 0, 0]
[1, 1, 1, 1, 1, 1, 1, 0, 0, 1]
[0, 1, 0, 0, 0, 1, 0, 0, 1, 0]
[1, 1, 0, 0, 0, 0, 0, 0, 1, 1]
[0, 0, 1, 1, 1, 1, 0, 0, 0, 0]
[0, 0, 0, 0, 1, 0, 0, 0, 0, 0]
[0, 0, 1, 0, 0, 0, 0, 1, 0, 0]
[0, 1, 0, 0, 0, 1, 0, 1, 0, 1]
[0, 0, 0, 0, 1, 0, 1, 1, 1, 0]

Vacuum Cleaner Position: 2 0
Room 1 is Dirty
Cleaning Room 1
Room 2 is already Clean
Room 3 is Dirty
Cleaning Room 3
Room 4 is Dirty
Cleaning Room 4
Room 5 is Dirty
Cleaning Room 5
Room 6 is already Clean
Room 7 is Dirty
Cleaning Room 7
Room 8 is already Clean
Room 9 is already Clean
Room 10 is already Clean
Room 11 is already Clean
Room 12 is Dirty
Cleaning Room 12
Room 13 is Dirty
Cleaning Room 13
Room 14 is already Clean
Room 15 is already Clean
Room 16 is already Clean
Room 17 is already Clean
Room 18 is Dirty
Cleaning Room 18
Room 19 is already Clean
Room 20 is already Clean
Room 21 is Dirty
Cleaning Room 21
Room 22 is Dirty
Cleaning Room 22
Room 23 is Dirty
Cleaning Room 23
Room 24 is Dirty
Cleaning Room 24
Room 25 is Dirty
Cleaning Room 25
Room 26 is Dirty
Cleaning Room 26
Room 27 is Dirty
Cleaning Room 27
Room 28 is already Clean
Room 29 is already Clean
Room 30 is Dirty
Cleaning Room 30
Room 31 is already Clean
Room 32 is Dirty
Cleaning Room 32
Room 33 is already Clean
Room 34 is already Clean
Room 35 is already Clean
Room 36 is Dirty
Cleaning Room 36
Room 37 is already Clean
Room 38 is already Clean
Room 39 is Dirty
Cleaning Room 39
Room 40 is already Clean
Room 41 is Dirty
Cleaning Room 41
Room 42 is Dirty
Cleaning Room 42
Room 43 is already Clean
Room 44 is already Clean
Room 45 is already Clean
Room 46 is already Clean
Room 47 is already Clean
Room 48 is already Clean
Room 49 is Dirty
Cleaning Room 49
Room 50 is Dirty
Cleaning Room 50
Room 51 is already Clean
Room 52 is already Clean
Room 53 is Dirty
Cleaning Room 53
Room 54 is Dirty
Cleaning Room 54
Room 55 is Dirty
Cleaning Room 55
Room 56 is Dirty
Cleaning Room 56
Room 57 is already Clean
Room 58 is already Clean
Room 59 is already Clean
Room 60 is already Clean
Room 61 is already Clean
Room 62 is already Clean
Room 63 is already Clean
Room 64 is already Clean
Room 65 is Dirty
Cleaning Room 65
Room 66 is already Clean
Room 67 is already Clean
Room 68 is already Clean
Room 69 is already Clean
Room 70 is already Clean
Room 71 is already Clean
Room 72 is already Clean
Room 73 is Dirty
Cleaning Room 73
Room 74 is already Clean
Room 75 is already Clean
Room 76 is already Clean
Room 77 is already Clean
Room 78 is Dirty
Cleaning Room 78
Room 79 is already Clean
Room 80 is already Clean
Room 81 is already Clean
Room 82 is Dirty
Cleaning Room 82
Room 83 is already Clean
Room 84 is already Clean
Room 85 is already Clean
Room 86 is Dirty
Cleaning Room 86
Room 87 is already Clean
Room 88 is Dirty
Cleaning Room 88
Room 89 is already Clean
Room 90 is Dirty
Cleaning Room 90
Room 91 is already Clean
Room 92 is already Clean
Room 93 is already Clean
Room 94 is already Clean
Room 95 is Dirty
Cleaning Room 95
Room 96 is already Clean
Room 97 is Dirty
Cleaning Room 97
Room 98 is Dirty
Cleaning Room 98
Room 99 is Dirty
Cleaning Room 99
Room 100 is already Clean

Final Room Status:
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

All rooms are Clean!
## Result

The Vacuum Cleaning Agent program was successfully executed. It identified dirty locations, cleaned them, and displayed the final room condition where all rooms were clean.
