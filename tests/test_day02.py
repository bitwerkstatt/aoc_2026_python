import pytest

from aoc.days import day02
from aoc.utils.io import read_example

DAY = 2


@pytest.mark.parametrize(
    ("part", "solve", "expected"),
    [
        (1, day02.part1, 16),
        (2, day02.part2, 32),
    ],
)
def test_example(part, solve, expected):
    if expected is None:
        pytest.skip("expected example result not set yet")
    assert solve(read_example(DAY, part)) == expected
