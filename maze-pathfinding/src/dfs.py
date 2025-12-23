"""
Depth-First Search (DFS) Module

This module implements the DFS algorithm for finding a path
in a maze from start to goal.
"""

from typing import List, Tuple, Optional, Set

from maze import Maze


def dfs(maze: Maze) -> Tuple[Optional[List[Tuple[int, int]]], int]:
    """
    Perform Depth-First Search to find a path from start to goal.
    
    DFS explores as far as possible along each branch before backtracking.
    It does not guarantee the shortest path but may find a solution faster
    in some cases.
    
    Args:
        maze (Maze): The maze object containing the grid and positions
        
    Returns:
        tuple: (path, visited_count) where:
            - path: List of positions (row, col) from start to goal, or None if no path exists
            - visited_count: Number of nodes visited during the search
    """
    if maze.start is None or maze.goal is None:
        return None, 0
    
    # Initialize DFS
    stack = [maze.start]
    visited = {maze.start: None}  # Maps position to its parent
    visited_count = 0
    
    while stack:
        current = stack.pop()
        visited_count += 1
        
        # Check if we reached the goal
        if current == maze.goal:
            break
        
        # Explore neighbors (reverse order to maintain consistent direction preference)
        neighbors = maze.get_neighbors(current[0], current[1])
        for neighbor in reversed(neighbors):  # Reverse to get consistent order
            if neighbor not in visited:
                visited[neighbor] = current
                stack.append(neighbor)
    
    # Reconstruct path if goal was reached
    if maze.goal not in visited:
        return None, visited_count
    
    path = []
    current = maze.goal
    while current is not None:
        path.append(current)
        current = visited[current]
    
    path.reverse()  # Reverse to get path from start to goal
    
    return path, visited_count
