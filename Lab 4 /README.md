# Lab 4 - Search Algorithm

## Water Jug Problem

## Theory
The Water Jug Problem is a state-space search task in Artificial Intelligence where two jugs of fixed capacities are used to measure an exact target volume.It uses Breadth-First Search (BFS) along with a queue to explore states systematically without repeating them, guaranteeing a shortest sequence of moves to reach the goal.

### Output
Enter the value of xmax: 4
Enter the value of ymax: 3
Enter the value of x: 0
Enter the value of y: 0
Enter the goal: 2

WATER JUG PROBLEM
=======================================================
Step  Jug X     Jug Y     Action
-------------------------------------------------------
0     0         0         Initial State
1     0         3         Fill Jug Y
2     3         0         Pour Y into X
3     3         3         Fill Jug Y
4     4         2         Pour Y into X
-------------------------------------------------------
Total moves: 4
