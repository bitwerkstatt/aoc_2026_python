"""Templates used by `aoc scaffold`."""

SOLUTION = '''"""Advent of Code 2026 – Day {day}."""


def part1(data: str) -> int | None:
    return None


def part2(data: str) -> int | None:
    return None
'''

TEST = """import pytest

from aoc.days import day{day:02d}
from aoc.utils.io import read_example

DAY = {day}


@pytest.mark.parametrize(
    ("part", "solve", "expected"),
    [
        (1, day{day:02d}.part1, None),
        (2, day{day:02d}.part2, None),
    ],
)
def test_example(part, solve, expected):
    if expected is None:
        pytest.skip("expected example result not set yet")
    assert solve(read_example(DAY, part)) == expected
"""
