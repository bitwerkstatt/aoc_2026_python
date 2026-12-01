"""Common input parsing helpers."""

import re

_INT_RE = re.compile(r"-?\d+")


def ints(text: str) -> list[int]:
    """All (possibly negative) integers in a string."""
    return [int(m) for m in _INT_RE.findall(text)]


def lines(text: str) -> list[str]:
    """Non-empty-trailing lines of the input."""
    return text.strip("\n").splitlines()


def blocks(text: str) -> list[str]:
    """Paragraphs separated by blank lines."""
    return [b for b in text.strip("\n").split("\n\n") if b]


def char_grid(text: str) -> list[list[str]]:
    return [list(line) for line in lines(text)]


def digit_grid(text: str) -> list[list[int]]:
    return [[int(c) for c in line] for line in lines(text)]
