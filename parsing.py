from typing import Any, Callable
from pathlib import Path
from src.mazegen.maze_config import MazeConfig


KEYS: list[str] = [
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT"
]


def parse_dimension(value: str, key: str) -> int:

    """Parse a config value as a positive integer dimension.

    Args:
        value: Raw text read from the config file (e.g. "20").
        key: Name of the config key being parsed (e.g. "WIDTH"),
            used in error messages.

    Returns:
        The value converted to an integer greater than 0.

    Raises:
        ValueError: If the value is not an integer or is not
            greater than 0.
    """

    try:
        dimension = int(value)
    except ValueError as e:
        raise ValueError(f"'{key}' must be an integer. Got: '{value}'") from e

    if dimension <= 0:
        raise ValueError(f"'{key}' must be greater than 0. Got: '{dimension}'")

    return dimension


def parse_cordinates(value: str, key: str) -> tuple[int, int]:

    """Parse a config value in the format "x,y" as a coordinate pair.

    Args:
        value: Raw text read from the config file (e.g. "19,14").
        key: Name of the config key being parsed (e.g. "EXIT"),
            used in error messages.

    Returns:
        A tuple (x, y) of two integers, both greater than or equal
        to 0.

    Raises:
        ValueError: If the value has no comma, does not split into
            exactly two parts, contains non-integer parts, or has a
            negative coordinate.
    """

    if "," not in value:
        raise ValueError(f"'{key}' format must be 'x,y'")
    try:
        x, y = value.strip().split(",")
    except ValueError as e:
        raise ValueError(
            f"Invalid values to '{key}'. Expected: 2 (x,y).") from e

    try:
        coordinates: tuple[int, int] = (int(x), int(y))
    except ValueError as e:
        raise ValueError(
            f"'{key}' must be an integer. Got: '{value}'") from e

    if any(n < 0 for n in coordinates):
        raise ValueError(
            f"'{key}' can't be negative.")

    return coordinates


def parse_output_file(file: str, key: str) -> str:

    path = Path(file)

    if path.is_dir():
        raise ValueError(f"'{key}' must be a file, "
                         f"not a directory. Got: '{file}'")

    exist: Path = path.parent

    if not exist:
        raise ValueError(f"'{key}' does not exist. Got: '{file}'")

    return file


def parse_perfect(value: str, key: str) -> bool:

    if value.upper() == "TRUE":
        return True

    if value.upper() == "FALSE":
        return False

    raise ValueError(f"{key} must be True or False. Got: {value}")


def check_config(config: str) -> MazeConfig:
    with open(config, "r") as file:

        raw: dict[str, str] = {}
        info: str = file.read()

        for line in info.splitlines():
            if line.startswith("#") or line.startswith("\n"):
                continue

            try:
                key, value = line.split("=", 1)
                key: str = key.strip().upper()
                value: str = value.strip()
                raw[key] = value
            except ValueError:
                print(f"Wrong format! Expected: 'X=Y'. Got: {line}")

        for key in KEYS:
            if key not in raw:
                raise KeyError(f"Missing: '{key}'")

        configuration: dict[str, Any] = {}

        for key, value in raw.items():
            try:
                parser: Callable[[str, str], Any] = checker[key]
                configuration[key.lower()] = parser(value, key)
            except ValueError as e:
                raise ValueError(str(e)) from e

        return MazeConfig(**configuration)


checker: dict[str, Callable[[str, str], Any]] = {
    "WIDTH": parse_dimension,
    "HEIGHT": parse_dimension,
    "ENTRY": parse_cordinates,
    "EXIT": parse_cordinates,
    "OUTPUT_FILE": parse_output_file,
    "PERFECT": parse_perfect,
}
