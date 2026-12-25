# Lab 3- 8 Puzzle Problem

## Theory
The 8-puzzle is an AI search problem consisting of eight numbered tiles and one blank space. The goal is to reach the target layout by sliding the blank up, down, left, or right. This program solves the 8 Puzzle problem using the Breadth-First Search (BFS) algorithm with a queue to find the shortest path and display each step, total moves, and the goal state.

### Output
STEP 0 | START
1 2 3
4 _ 6
7 5 8
Action: Initial state

STEP 1 | DOWN
1 2 3
4 5 6
7 _ 8
Action: Move blank DOWN

STEP 2 | RIGHT
1 2 3
4 5 6
7 8 _
Action: Move blank RIGHT
Total steps: 2
Goal state reached successfully!
