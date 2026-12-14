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
