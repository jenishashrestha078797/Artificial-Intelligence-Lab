# Search Algorithm

## 1. Missionaries and Cannibals Problem
A state-space search puzzle in which three missionaries and three cannibals must reach the opposite shore in a two-seat boat. Whenever missionaries are on a side, they cannot be fewer in number than the cannibals there. This is solved with breadth-first search, where transition rules and a next-state generator explore valid crossings until the shortest safe route is found.

## 2. Man, Lion, Goat, and Cabbage Problem
An AI search puzzle where a person crosses a river with a lion, a goat, and a cabbage, taking only one item in the boat at a time. The lion cannot be left alone with the goat, and the goat cannot be left alone with the cabbage. Breadth-first search tests allowed moves and builds new states to get everything safely to the other side.

## 3. Tower of Hanoi
A classic AI and recursion puzzle with three poles and disks stacked from biggest at the bottom to smallest on top. You move one disk at a time to reach the final pole using the middle pole, without ever putting a big disk on a small one. Recursion breaks the task into smaller moves and prints every step plus the total count.
