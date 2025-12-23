# Maze Pathfinding using BFS and DFS

This project provides a clear and concise implementation of Breadth-First Search (BFS) and Depth-First Search (DFS) algorithms to find a path in a 2D grid-based maze. It is designed to be easy to understand for beginners in AI and search algorithms, making it suitable for university submissions and as a learning resource.

## Project Overview

The goal of this project is to demonstrate and compare two fundamental graph traversal algorithms, BFS and DFS, in the context of solving a maze. The program loads a predefined maze, applies both algorithms to find a path from a start point ('S') to a goal point ('G'), and then displays the results, including the path taken and the number of nodes visited.

## The Maze Pathfinding Problem

Maze pathfinding is a classic problem in computer science and artificial intelligence. The maze is represented as a 2D grid where each cell can be one of the following:

- `0`: A free space that can be traversed.
- `1`: A wall or obstacle that blocks the path.
- `'S'`: The starting position.
- `'G'`: The goal position.

The objective is to find a sequence of moves from the start position to the goal position, moving only through free spaces.

## Algorithms Implemented

### Breadth-First Search (BFS)

BFS is a graph traversal algorithm that explores all the neighbor nodes at the present depth prior to moving on to the nodes at the next depth level. In the context of a maze, this means it explores all reachable cells one step away from the start, then all cells two steps away, and so on. This method guarantees that the first time the goal is reached, the path found is the shortest possible path in terms of the number of steps.

### Depth-First Search (DFS)

DFS is another graph traversal algorithm that explores as far as possible along each branch before backtracking. It starts at the root (or an arbitrary node) and explores each branch to its deepest point before moving to the next branch. Unlike BFS, DFS does not guarantee the shortest path. It may find a longer path to the goal, but it can be more memory-efficient in certain cases, especially for very wide mazes.

## BFS vs. DFS Comparison

Here is a comparison of BFS and DFS for pathfinding in a grid-based maze:

| Feature          | Breadth-First Search (BFS)                               | Depth-First Search (DFS)                                  |
| ---------------- | -------------------------------------------------------- | --------------------------------------------------------- |
| **Optimality**   | Guarantees the shortest path (in unweighted graphs).     | Does not guarantee the shortest path.                     |
| **Completeness** | Complete (always finds a solution if one exists).        | Complete (if the graph is finite).                        |
| **Time Complexity**| O(V + E), where V is vertices and E is edges.            | O(V + E), where V is vertices and E is edges.             |
| **Space Complexity**| O(V), can be very high for wide mazes.                   | O(H), where H is the maximum depth, often more space-efficient. |
| **Strategy**     | Explores level by level.                                 | Explores as deep as possible before backtracking.         |

## How to Run the Project

This project is written in Python and does not require any external libraries. You can run it directly from the command line.

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd maze-pathfinding
    ```

2.  **Run the main program:**

    Navigate to the `src` directory and run the `main.py` script:

    ```bash
    cd src
    python3 main.py
    ```

## Example Output

When you run the program, you will see the following output, showing the original maze, the paths found by BFS and DFS, and a comparison of their performance.

```
============================================================
Maze Pathfinding using BFS and DFS
============================================================

Original Maze:
======================
| 1 1 1 1 1 1 1 1 1 1 |
| 1 S 0 0 0 0 0 0 0 1 |
| 1 1 1 1 1 1 1 1 0 1 |
| 1 0 0 0 0 0 0 0 0 1 |
| 1 0 1 1 1 1 1 1 1 1 |
| 1 0 1 0 0 0 0 0 0 1 |
| 1 0 1 0 1 1 1 1 0 1 |
| 1 0 0 0 0 0 0 0 0 1 |
| 1 1 1 1 1 1 1 1 G 1 |
| 1 1 1 1 1 1 1 1 1 1 |
======================

============================================================
BFS Results:
============================================================
Path found! Number of steps: 28
Positions visited: 36

Path: [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (2, 8), (3, 8), (3, 7), (3, 6), (3, 5), (3, 4), (3, 3), (3, 2), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (7, 4), (7, 5), (7, 6), (7, 7), (7, 8), (8, 8)]

Maze with BFS path marked with '*':
======================
| 1 1 1 1 1 1 1 1 1 1 |
| 1 S * * * * * * * 1 |
| 1 1 1 1 1 1 1 1 * 1 |
| 1 * * * * * * * * 1 |
| 1 * 1 1 1 1 1 1 1 1 |
| 1 * 1 0 0 0 0 0 0 1 |
| 1 * 1 0 1 1 1 1 0 1 |
| 1 * * * * * * * * 1 |
| 1 1 1 1 1 1 1 1 G 1 |
| 1 1 1 1 1 1 1 1 1 1 |
======================

============================================================
DFS Results:
============================================================
Path found! Number of steps: 32
Positions visited: 33

Path: [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (2, 8), (3, 8), (3, 7), (3, 6), (3, 5), (3, 4), (3, 3), (3, 2), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (6, 3), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7), (5, 8), (6, 8), (7, 8), (8, 8)]

Maze with DFS path marked with '*':
======================
| 1 1 1 1 1 1 1 1 1 1 |
| 1 S * * * * * * * 1 |
| 1 1 1 1 1 1 1 1 * 1 |
| 1 * * * * * * * * 1 |
| 1 * 1 1 1 1 1 1 1 1 |
| 1 * 1 * * * * * * 1 |
| 1 * 1 * 1 1 1 1 * 1 |
| 1 * * * 0 0 0 0 * 1 |
| 1 1 1 1 1 1 1 1 G 1 |
| 1 1 1 1 1 1 1 1 1 1 |
======================

============================================================
Algorithm Comparison:
============================================================
BFS steps: 28 (Optimal)
DFS steps: 32
BFS visited: 36 nodes
DFS visited: 33 nodes

✓ BFS found the optimal (shortest) path!

============================================================
End of Maze Pathfinding Demonstration
============================================================
```
