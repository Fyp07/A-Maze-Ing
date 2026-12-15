from pydantic import BaseModel, Field


class Grid(BaseModel):
    width: int = Field(gt=0, frozen=True)
    height: int = Field(gt=0, frozen=True)
