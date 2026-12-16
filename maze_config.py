from pydantic import BaseModel, Field, model_validator
from typing_extensions import Self


class MazeConfig(BaseModel):

    width: int = Field(gt=3)
    height: int = Field(gt=3)
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool

    @model_validator(mode="after")
    def validate_config(self) -> Self:

        if self.entry == self.exit:
            raise ValueError("'ENTRY' and 'EXIT' must be different "
                             f"positions. Both are {self.entry}.")

        entry_x, entry_y = self.entry
        if entry_x >= self.width or entry_y >= self.height:
            raise ValueError("'ENTRY' is outside of the grid. "
                             f"Got (X={entry_x},Y={entry_y}).")

        exit_x, exit_y = self.exit
        if exit_x >= self.width or exit_y >= self.height:
            raise ValueError("'EXIT' is outside of the grid. "
                             f"Got (X={exit_x},Y={exit_y}).")

        return self

    def get_42_cells(self, width: int, height: int,
                     pattern: list[tuple[int, int]]) -> list[tuple[int, int]]:

        if width < 9 or height < 7:
            print("'42' pattern omitted: grid is smaller than 9x7."
                  f"Got {width}x{height}.")
            return []

        corner_x: int = (width - 7) // 2
        corner_y: int = (height - 5) // 2

        cells = []
        for x, y in pattern:
            cells.append((x + corner_x, y + corner_y))

        return cells
