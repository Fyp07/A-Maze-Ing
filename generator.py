from pydantic import BaseModel, Field


class MazeGenerator(BaseModel):

    width: int = Field()
    height: int
    entry: int
    exit: int
    output_file: str
    perfect: bool
