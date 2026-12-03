import pytest

from aoc.days import day03
from aoc.utils.io import read_example

DAY = 3


@pytest.mark.parametrize(
    ("part", "solve", "expected"),
    [
        (1, day03.part1, 5),
        (2, day03.part2, 6),
    ],
)
def test_example(part, solve, expected):
    if expected is None:
        pytest.skip("expected example result not set yet")
    assert solve(read_example(DAY, part)) == expected

