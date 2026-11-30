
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
        width = int(value)
    except ValueError as e:
        raise ValueError(f"'{key}' must be an integer. Got: '{value}'") from e

    if width <= 0:
        raise ValueError(f"'{key}' must be greater than 0. Got: '{width}'")

    return width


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


def check_config(config: str):
    with open(config, "r") as file:
        info: str = file.read()
        for line in info.splitlines():
            if line.startswith("#") or line.startswith("\n"):
                continue
            splited_line: list[str] = line.split("=", 1)
            if len(splited_line) != 2:
                raise ValueError("Error")
            if not splited_line[0]:
                raise ValueError("Error")
            ...


def main() -> None:
    try:
        parse_cordinates("1, 2, 3", "EXIT")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
