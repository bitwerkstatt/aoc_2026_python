import pytest

from aoc.days import day04
from aoc.utils.io import read_example

DAY = 4


@pytest.mark.parametrize(
    ("part", "solve", "expected"),
    [
        (1, day04.part1, 16),
        (2, day04.part2, 16),
    ],
)
def test_example(part, solve, expected):
    if expected is None:
        pytest.skip("expected example result not set yet")
    assert solve(read_example(DAY, part)) == expected
