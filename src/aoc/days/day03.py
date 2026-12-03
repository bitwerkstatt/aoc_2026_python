"""Advent of Code 2026 – Day 3."""
from aoc.utils.parsing import char_grid


def tree_positions(forest: list[list[str]]) -> set[tuple[int, int]]:
    return {(y, x) for y, row in enumerate(forest) for x, c in enumerate(row) if c == "#"}


def part1(data: str) -> int | None:
    forest = char_grid(data)
    height = len(forest)
    trees = tree_positions(forest)
    tree_xs_per_row = [[x for x, c in enumerate(row) if c == "#"] for row in forest]

    square_count = 0
    for top_y, tree_xs in enumerate(tree_xs_per_row):
        for i, left_x in enumerate(tree_xs):
            for right_x in tree_xs[i + 1:]:
                side_length = right_x - left_x
                bottom_y = top_y + side_length
                if bottom_y >= height:
                    break
                if (bottom_y, left_x) in trees and (bottom_y, right_x) in trees:
                    square_count += 1
    return square_count


def part2(data: str) -> int | None:
    forest = char_grid(data)
    trees = tree_positions(forest)

    side_hits = 0
    for start_y, start_x in trees:
        for end_y, end_x in trees:
            side_y, side_x = end_y - start_y, end_x - start_x
            if side_y == 0 and side_x == 0: 
                continue
            perp_y, perp_x = side_x, -side_y 
            if (end_y + perp_y, end_x + perp_x) in trees and (
                start_y + perp_y,
                start_x + perp_x,
            ) in trees:
                side_hits += 1
    square_count = side_hits // 4
    return square_count
