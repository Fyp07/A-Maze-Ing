from pydantic import BaseModel


class MazeConfig(BaseModel):

    width: int
    height: int
