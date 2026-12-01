"""2D grid helpers. Coordinates are (row, col)."""

from collections.abc import Iterator
from typing import NamedTuple


class Point(NamedTuple):
    r: int
    c: int

    def __add__(self, other: tuple[int, int]) -> Point:  # type: ignore[override]
        return Point(self.r + other[0], self.c + other[1])

    def __sub__(self, other: tuple[int, int]) -> Point:
        return Point(self.r - other[0], self.c - other[1])

    def manhattan(self, other: tuple[int, int]) -> int:
        return abs(self.r - other[0]) + abs(self.c - other[1])


UP, RIGHT, DOWN, LEFT = Point(-1, 0), Point(0, 1), Point(1, 0), Point(0, -1)
DIRS4 = (UP, RIGHT, DOWN, LEFT)
DIRS8 = (*DIRS4, Point(-1, -1), Point(-1, 1), Point(1, -1), Point(1, 1))
ARROWS = {"^": UP, ">": RIGHT, "v": DOWN, "<": LEFT}


def turn_right(d: Point) -> Point:
    return Point(d.c, -d.r)


def turn_left(d: Point) -> Point:
    return Point(-d.c, d.r)


class Grid:
    """Rectangular character grid with bounds-aware access."""

    def __init__(self, text: str) -> None:
        self.rows = [list(line) for line in text.strip("\n").splitlines()]
        self.height = len(self.rows)
        self.width = len(self.rows[0]) if self.rows else 0

    def __contains__(self, p: tuple[int, int]) -> bool:
        return 0 <= p[0] < self.height and 0 <= p[1] < self.width

    def __getitem__(self, p: tuple[int, int]) -> str:
        return self.rows[p[0]][p[1]]

    def __setitem__(self, p: tuple[int, int], value: str) -> None:
        self.rows[p[0]][p[1]] = value

    def get(self, p: tuple[int, int], default: str | None = None) -> str | None:
        return self[p] if p in self else default

    def points(self) -> Iterator[Point]:
        for r in range(self.height):
            for c in range(self.width):
                yield Point(r, c)

    def find(self, ch: str) -> Point | None:
        return next((p for p in self.points() if self[p] == ch), None)

    def find_all(self, ch: str) -> list[Point]:
        return [p for p in self.points() if self[p] == ch]

    def neighbors(self, p: tuple[int, int], diagonal: bool = False) -> Iterator[Point]:
        base = Point(*p)
        for d in DIRS8 if diagonal else DIRS4:
            q = base + d
            if q in self:
                yield q

    def __str__(self) -> str:
        return "\n".join("".join(row) for row in self.rows)
