"""
Maze Pathfinding - Main Program

This program demonstrates BFS and DFS algorithms for finding paths in a maze.
It loads a predefined maze, finds paths using both algorithms, and displays results.
"""

from maze import Maze
from bfs import bfs
from dfs import dfs


def print_path_result(algorithm_name: str, path: list, visited_count: int, maze: Maze):
    """
    Print the results of a pathfinding algorithm.
    
    Args:
        algorithm_name (str): Name of the algorithm (BFS or DFS)
        path (list): The path found by the algorithm
        visited_count (int): Number of nodes visited
        maze (Maze): The maze object
    """
    print(f"\n{'='*60}")
    print(f"{algorithm_name} Results:")
    print(f"{'='*60}")
    
    if path is None:
        print(f"No path found from S to G using {algorithm_name}!")
    else:
        print(f"Path found! Number of steps: {len(path) - 1}")
        print(f"Positions visited: {visited_count}")
        print(f"\nPath: {path}")
        
        # Create a copy of the maze and mark the path
        maze_copy = maze.copy()
        maze_copy.mark_path(path)
        print(f"\nMaze with {algorithm_name} path marked with '*':")
        maze_copy.print_maze()


def main():
    """Main function to run the maze pathfinding demonstration."""
    print("="*60)
    print("Maze Pathfinding using BFS and DFS")
    print("="*60)
    
    # Define a sample maze
    # 0 = free space, 1 = wall, S = start, G = goal
    maze_grid = [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 'S', 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 'G', 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]
    
    # Create maze object
    maze = Maze(maze_grid)
    
    print("\nOriginal Maze:")
    maze.print_maze()
    
    # Run BFS
    bfs_path, bfs_visited = bfs(maze)
    print_path_result("BFS", bfs_path, bfs_visited, maze)
    
    # Run DFS
    dfs_path, dfs_visited = dfs(maze)
    print_path_result("DFS", dfs_path, dfs_visited, maze)
    
    # Comparison
    print("\n" + "="*60)
    print("Algorithm Comparison:")
    print("="*60)
    
    if bfs_path and dfs_path:
        print(f"BFS steps: {len(bfs_path) - 1} (Optimal)")
        print(f"DFS steps: {len(dfs_path) - 1}")
        print(f"BFS visited: {bfs_visited} nodes")
        print(f"DFS visited: {dfs_visited} nodes")
        
        if len(bfs_path) <= len(dfs_path):
            print("\n[OK] BFS found the optimal (shortest) path!")
        else:
            print("\nNote: DFS may not find the shortest path, but it found a valid path.")
    else:
        print("One or both algorithms failed to find a path.")
    
    print("\n" + "="*60)
    print("End of Maze Pathfinding Demonstration")
    print("="*60)


if __name__ == "__main__":
    main()
