"""Command line interface: `uv run aoc <command> [day]`."""

import argparse
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

from aoc import template
from aoc.runner import format_duration, run_day
from aoc.utils.io import EXAMPLES, ROOT, input_path

YEAR = 2026
DAYS_DIR = ROOT / "src" / "aoc" / "days"
TESTS_DIR = ROOT / "tests"
USER_AGENT = "aoc_2026_python personal solutions runner (urllib)"


def _write_if_missing(path: Path, content: str) -> None:
    if path.exists():
        print(f"  skip   {path.relative_to(ROOT)} (exists)")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    print(f"  create {path.relative_to(ROOT)}")


def scaffold(day: int) -> None:
    _write_if_missing(DAYS_DIR / f"day{day:02d}.py", template.SOLUTION.format(day=day))
    _write_if_missing(TESTS_DIR / f"test_day{day:02d}.py", template.TEST.format(day=day))
    _write_if_missing(EXAMPLES / f"{day:02d}.txt", "")


def _session_token() -> str | None:
    token = os.environ.get("AOC_SESSION")
    if token:
        return token.strip()
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text().splitlines():
            key, _, value = line.partition("=")
            if key.strip() == "AOC_SESSION":
                return value.strip().strip("\"'")
    return None


def download(day: int) -> None:
    target = input_path(day)
    if target.exists():
        print(f"Input already present: {target.relative_to(ROOT)}")
        return
    token = _session_token()
    if not token:
        sys.exit("AOC_SESSION not set (environment variable or .env file).")
    request = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={"Cookie": f"session={token}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(request) as response:
            content = response.read().decode()
    except urllib.error.HTTPError as e:
        sys.exit(f"Download failed: HTTP {e.code} {e.reason}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content)
    print(f"Saved {target.relative_to(ROOT)}")


def available_days() -> list[int]:
    return sorted(int(p.stem[3:]) for p in DAYS_DIR.glob("day[0-9][0-9].py"))


def run_all() -> None:
    total = 0.0
    for day in available_days():
        if input_path(day).exists():
            total += run_day(day)
        else:
            print(f"Day {day:02d}: no input")
    print(f"\nTotal: {format_duration(total)}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc", description=f"Advent of Code {YEAR}")
    sub = parser.add_subparsers(dest="command", required=True)

    day_arg = argparse.ArgumentParser(add_help=False)
    day_arg.add_argument("day", type=int, choices=range(1, 26), metavar="DAY")

    sub.add_parser("scaffold", parents=[day_arg], help="create solution, test and example files")
    sub.add_parser("download", parents=[day_arg], help="download puzzle input")
    solve = sub.add_parser("solve", parents=[day_arg], help="run a solution")
    solve.add_argument("-p", "--part", type=int, choices=(1, 2))
    solve.add_argument("-e", "--example", action="store_true", help="use example input")
    sub.add_parser("all", help="run all solutions")

    args = parser.parse_args()
    match args.command:
        case "scaffold":
            scaffold(args.day)
        case "download":
            download(args.day)
        case "solve":
            parts = (args.part,) if args.part else (1, 2)
            run_day(args.day, parts, example=args.example)
        case "all":
            run_all()


if __name__ == "__main__":
    main()
