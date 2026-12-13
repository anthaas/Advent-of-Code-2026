#!/usr/bin/env python3

import math

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def split_blocks(grid: list[str]) -> list[list[str]]:
    size = len(grid)
    width = len(grid[0])
    return [[row[c : c + size] for row in grid] for c in range(0, width - 1, size - 1)]


def find_position(grid: list[str], char: str) -> tuple[int, int]:
    for r, row in enumerate(grid):
        c = row.find(char)
        if c != -1:
            return r, c


def find_path(grid: list[str]) -> int:
    start, end = find_position(grid, "@"), find_position(grid, "S")
    visited = {start}
    positions = {start}
    steps = 0
    while positions:
        if end in positions:
            return steps
        next_positions = set()
        for r, c in positions:
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if grid[nr][nc] != "#" and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    next_positions.add((nr, nc))
        positions = next_positions
        steps += 1


def find_steps_for_region(region: list[str]) -> int:
    return sum(find_path(block) for block in split_blocks(region))


def main() -> None:
    with open("input.txt") as f:
        world = [text.splitlines() for text in f.read().strip().split("\n\n")]

    steps = [find_steps_for_region(region) for region in world]
    print(math.prod(steps))


if __name__ == "__main__":
    main()
