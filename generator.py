from pydantic import BaseModel, Field


class MazeGenerator(BaseModel):

    width: int = Field()
    height: int
    entry: int
    exit: int
    output_file: str
    perfect: bool

    def generate_grid(x):
        for _ in range(0, x):
            pass
    
    def teste():
        ...

    def teste2():
        ...
