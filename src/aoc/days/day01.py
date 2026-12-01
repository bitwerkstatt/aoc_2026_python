"""Advent of Code 2026 – Day 1."""

from collections import Counter
from math import prod
from aoc.utils.parsing import ints

def work(data: str, most:bool) -> int:
    numbers = ints(data)
    counter = Counter(numbers)
    the_three = counter.most_common(3) if most else counter.most_common()[-3:]
    return prod(n for n,_ in the_three)

def part1(data: str) -> int | None:
    return work(data, True)


def part2(data: str) -> int | None:
    return work(data, False)