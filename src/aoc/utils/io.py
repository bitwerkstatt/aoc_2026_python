"""Locating and reading data files."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data"
INPUTS = DATA / "inputs"
EXAMPLES = DATA / "examples"
PUZZLES = DATA / "puzzles"


def input_path(day: int) -> Path:
    return INPUTS / f"{day:02d}.txt"


def example_path(day: int, part: int | None = None) -> Path:
    """Example file for a day; `part=2` looks for `NN-2.txt` and falls back to `NN.txt`."""
    if part is not None and part > 1:
        specific = EXAMPLES / f"{day:02d}-{part}.txt"
        if specific.exists():
            return specific
    return EXAMPLES / f"{day:02d}.txt"


def read_input(day: int) -> str:
    return input_path(day).read_text()


def read_example(day: int, part: int | None = None) -> str:
    return example_path(day, part).read_text()
