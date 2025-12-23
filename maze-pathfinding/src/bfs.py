"""
Breadth-First Search (BFS) Module

This module implements the BFS algorithm for finding the shortest path
in a maze from start to goal.
"""

from collections import deque
from typing import List, Tuple, Optional

from maze import Maze


def bfs(maze: Maze) -> Tuple[Optional[List[Tuple[int, int]]], int]:
    """
    Perform Breadth-First Search to find the shortest path from start to goal.
    
    BFS explores all nodes at the present depth before moving to nodes at 
    the next depth level, guaranteeing the shortest path in an unweighted graph.
    
    Args:
        maze (Maze): The maze object containing the grid and positions
        
    Returns:
        tuple: (path, visited_count) where:
            - path: List of positions (row, col) from start to goal, or None if no path exists
            - visited_count: Number of nodes visited during the search
    """
    if maze.start is None or maze.goal is None:
        return None, 0
    
    # Initialize BFS
    queue = deque([maze.start])
    visited = {maze.start: None}  # Maps position to its parent
    visited_count = 0
    
    while queue:
        current = queue.popleft()
        visited_count += 1
        
        # Check if we reached the goal
        if current == maze.goal:
            break
        
        # Explore neighbors
        for neighbor in maze.get_neighbors(current[0], current[1]):
            if neighbor not in visited:
                visited[neighbor] = current
                queue.append(neighbor)
    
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
