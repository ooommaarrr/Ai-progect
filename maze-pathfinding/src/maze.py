"""
Maze Module

This module contains the Maze class which represents a 2D grid maze
and provides methods for pathfinding and visualization.
"""

class Maze:
    """
    A class representing a 2D grid maze.
    
    The maze uses the following representation:
    - 0: Free space
    - 1: Wall
    - 'S': Start position
    - 'G': Goal position
    - '*': Path (used after solving)
    """
    
    def __init__(self, grid):
        """
        Initialize the maze with a 2D grid.
        
        Args:
            grid (list of lists): The 2D grid representing the maze
        """
        self.grid = [row[:] for row in grid]  # Deep copy
        self.rows = len(grid)
        self.cols = len(grid[0]) if self.rows > 0 else 0
        self.start = None
        self.goal = None
        
        # Find start and goal positions
        self._find_positions()
    
    def _find_positions(self):
        """Find the start (S) and goal (G) positions in the maze."""
        for i in range(self.rows):
            for j in range(self.cols):
                if self.grid[i][j] == 'S':
                    self.start = (i, j)
                elif self.grid[i][j] == 'G':
                    self.goal = (i, j)
    
    def is_valid(self, row, col):
        """
        Check if a position is valid (within bounds and not a wall).
        
        Args:
            row (int): Row index
            col (int): Column index
            
        Returns:
            bool: True if the position is valid, False otherwise
        """
        return (0 <= row < self.rows and 
                0 <= col < self.cols and 
                self.grid[row][col] != 1)
    
    def get_neighbors(self, row, col):
        """
        Get valid neighboring positions (up, down, left, right).
        
        Args:
            row (int): Current row index
            col (int): Current column index
            
        Returns:
            list: List of valid neighboring positions as tuples (row, col)
        """
        neighbors = []
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if self.is_valid(new_row, new_col):
                neighbors.append((new_row, new_col))
        
        return neighbors
    
    def print_maze(self):
        """Print the current state of the maze."""
        print("=" * (self.cols * 2 + 2))
        for row in self.grid:
            print("|", end=" ")
            for cell in row:
                print(cell, end=" ")
            print("|")
        print("=" * (self.cols * 2 + 2))
    
    def mark_path(self, path):
        """
        Mark the path with '*' in the maze grid.
        
        Args:
            path (list): List of positions (row, col) representing the path
        """
        for row, col in path:
            if self.grid[row][col] not in ['S', 'G']:
                self.grid[row][col] = '*'
    
    def copy(self):
        """
        Create a deep copy of the maze.
        
        Returns:
            Maze: A new Maze instance with the same grid
        """
        return Maze(self.grid)
