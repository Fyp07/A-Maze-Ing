from magicvalues import MagicValues, OPPOSITE
from maze_config import MazeConfig
import random


class MazeGenerator():
    def __init__(self, maze: MazeConfig):
        self.width = maze.width
        self.height = maze.height
        self.config = maze
        self.blocked: set[tuple[int, int]] = set()
        random.seed(maze.seed)
        self.grid = list[list[int]] = []
        self.generate_grid() 


    def generate_grid(self):
        for _ in range(self.height):
            row = [MagicValues.CLOSED.value for _ in range(self.width)]
            self.grid.append(row)

    
    def kruscal(self):
        papa = {}
        walls = []
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) is in self.blocked:
                    continue
                papa[x, y] = x, y
                if (x + 1) < self.width and (x + 1, y) not in self.blocked:
                    walls.append((x, y), (x + 1, y), MagicValues.EAST)
                if (y + 1) < self.height and (x, y + 1) not in self.blocked:
                    walls.append((x, y), (x, y + 1), MagicValues.SOUTH)


    
