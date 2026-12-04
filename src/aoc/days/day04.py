"""Advent of Code 2026 – Day 4."""

from aoc.utils.parsing import lines

def minimal_instr(barcode: str) -> int:
    n = len(barcode)
    for p in range(1, n + 1):
        slots = [None] * p
        for i, c in enumerate(barcode):
            if c == '?':
                continue
            r = i % p
            if slots[r] is None:
                slots[r] = c
            elif slots[r] != c:
                break
        else:
            return p
    return n

def part1(data: str) -> int | None:
    barcodes = lines(data)
    return sum([minimal_instr(barcode) for barcode in barcodes ])


def part2(data: str) -> int | None:
    barcodes = lines(data)
    giant_barcode = "".join([b for b in barcodes]).replace("\n","")
    return minimal_instr(giant_barcode)
