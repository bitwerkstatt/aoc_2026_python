import pytest

from aoc.days import day01
from aoc.utils.io import read_example

DAY = 1


@pytest.mark.parametrize(
    ("part", "solve", "expected"),
    [
        (1, day01.part1, None),
        (2, day01.part2, None),
    ],
)
def test_example(part, solve, expected):
    if expected is None:
        pytest.skip("expected example result not set yet")
    assert solve(read_example(DAY, part)) == expected
