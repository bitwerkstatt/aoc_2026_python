"""Advent of Code 2026 – Day 1."""

from collections import Counter
from math import prod
from aoc.utils.parsing import ints

def part1(data: str) -> int | None:
    numbers = ints(data)
    counter = Counter(numbers)
    three_most_common = counter.most_common(3)
    return prod(n for n,_ in three_most_common)


def part2(data: str) -> int | None:
    numbers = ints(data)
    counter = Counter(numbers)
    three_least_common = counter.most_common()[-3:]
    return prod(n for n,_ in three_least_common)
