# Advent of Code 2026 – Python

Lösungen für [Advent of Code 2026](https://adventofcode.com/2026) in Python, verwaltet mit [uv](https://docs.astral.sh/uv/).

## Setup

```sh
uv sync
echo 'AOC_SESSION=<session-cookie>' > .env   # für Downloads (gitignored)
```

## Workflow

```sh
uv run aoc scaffold 3        # src/aoc/days/day03.py, tests/test_day03.py, data/examples/03.txt
uv run aoc download 3        # data/inputs/03.txt
uv run aoc solve 3 -e        # mit Beispiel-Input
uv run aoc solve 3           # beide Teile mit echtem Input
uv run aoc solve 3 -p 2      # nur Teil 2
uv run aoc all               # alle Tage mit Laufzeiten
uv run pytest                # Beispiel-Tests
uv run ruff check --fix && uv run ruff format
```

## Struktur

- `src/aoc/days/dayNN.py` – `part1(data: str)` / `part2(data: str)`
- `src/aoc/utils/` – Helfer (`io`, `parsing`, `grid`)
- `data/examples/NN.txt` (optional `NN-2.txt` für Teil 2) – Beispiele, eingecheckt
- `data/inputs/`, `data/puzzles/` – persönliche Inputs/Aufgaben, **nicht** eingecheckt
