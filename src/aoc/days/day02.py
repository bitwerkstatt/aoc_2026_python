"""Advent of Code 2026 – Day 2."""

from itertools import pairwise
from aoc.utils.parsing import lines

SEQUENCE = "roygbv"
POSITION = {c: i for i, c in enumerate(SEQUENCE)}
REARRANGER = "rvbgyo"

def rearrange_program(program: str) -> str:
    return "".join(c * program.count(c) for c in REARRANGER)

def calc_distance(program: str) -> int:
    n = len(SEQUENCE)
    positions = [0, *(POSITION[c] for c in program)]
    return sum((b - a - 1) % n + 1 for a, b in pairwise(positions))

def part1(data: str) -> int | None:
    program = lines(data)[0]
    return calc_distance(program)


def part2(data: str) -> int | None:
    program = lines(data)[0]
    rearranged = rearrange_program(program)
    return calc_distance(rearranged)

