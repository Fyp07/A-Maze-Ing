from enum import Enum


class MagicValues(Enum):
    OPEN = 0b0000
    NORTH = 0b1000
    SOUTH = 0b0100
    EAST = 0b0010
    WEST = 0b0001
    CLOSED = 0b1111


OPPOSITE: dict[int, int] = {
    MagicValues.NORTH.value: MagicValues.SOUTH.value,
    MagicValues.EAST.value: MagicValues.WEST.value,
    MagicValues.SOUTH.value: MagicValues.NORTH.value,
    MagicValues.WEST.value: MagicValues.EAST.value,
}
