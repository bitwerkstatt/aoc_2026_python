"""Load and run daily solutions with timing."""

import importlib
import time
from collections.abc import Callable
from types import ModuleType
from typing import Any

from aoc.utils.io import read_example, read_input


def load_day(day: int) -> ModuleType:
    return importlib.import_module(f"aoc.days.day{day:02d}")


def format_duration(seconds: float) -> str:
    if seconds < 1e-3:
        return f"{seconds * 1e6:.1f} µs"
    if seconds < 1:
        return f"{seconds * 1e3:.2f} ms"
    return f"{seconds:.2f} s"


def timed(fn: Callable[[str], Any], data: str) -> tuple[Any, float]:
    start = time.perf_counter()
    result = fn(data)
    return result, time.perf_counter() - start


def run_day(day: int, parts: tuple[int, ...] = (1, 2), example: bool = False) -> float:
    """Run the given parts of a day, print results, return total runtime in seconds."""
    module = load_day(day)
    total = 0.0
    print(f"Day {day:02d}{' (example)' if example else ''}")
    for part in parts:
        data = read_example(day, part) if example else read_input(day)
        result, elapsed = timed(getattr(module, f"part{part}"), data)
        total += elapsed
        shown = "✖ not implemented" if result is None else result
        print(f"  Part {part}: {shown}  ({format_duration(elapsed)})")
    return total
