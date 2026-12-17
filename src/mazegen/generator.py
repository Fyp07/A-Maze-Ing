from .magicvalues import MagicValues, OPPOSITE
from .maze_config import MazeConfig
import random


class MazeGenerator():
    def __init__(self, maze: MazeConfig):
        self.width = maze.width
        self.height = maze.height
        self.config = maze
        self.blocked: set[tuple[int, int]] = set()
        random.seed(maze.seed)
        self.grid: list[list[int]] = []
        self.generate_grid()

    def generate_grid(self) -> None:
        for _ in range(self.height):
            row = [MagicValues.CLOSED.value for _ in range(self.width)]
            self.grid.append(row)

    def kruskal(self) -> None:
        papa = {}
        walls = []
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) in self.blocked:
                    continue
                papa[x, y] = x, y
                if (x + 1) < self.width and (x + 1, y) not in self.blocked:
                    walls.append(((x, y), (x + 1, y), MagicValues.EAST))
                if (y + 1) < self.height and (x, y + 1) not in self.blocked:
                    walls.append(((x, y), (x, y + 1), MagicValues.SOUTH))

        def find(cell: tuple[int, int]) -> tuple[int, int]:
            if papa[cell] != cell:
                papa[cell] = find(papa[cell])
            return papa[cell]

        def union(cell1: tuple[int, int], cell2: tuple[int, int]) -> bool:
            source1 = find(cell1)
            source2 = find(cell2)
            if source1 != source2:
                papa[source1] = source2
                return True
            return False

        random.shuffle(walls)
        for wall in walls:
            cell1, cell2, direction = wall
            x1, y1 = cell1
            x2, y2 = cell2
            if union(cell1, cell2):
                self.grid[y1][x1] &= ~direction.value
                self.grid[y2][x2] &= ~OPPOSITE[direction.value]
