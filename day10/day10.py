#!/usr/bin/env python3

import math

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
WALL = "#"


def split_blocks(grid: list[str]) -> list[list[str]]:
    size = len(grid)
    width = len(grid[0])
    return [[row[c : c + size] for row in grid] for c in range(0, width - 1, size - 1)]


def find_position(grid: list[str], char: str) -> tuple[int, int]:
    for r, row in enumerate(grid):
        c = row.find(char)
        if c != -1:
            return r, c


def find_steps_for_region(region: list[str]) -> int:
    return sum(
        distances_to(block, find_position(block, "S"))[find_position(block, "@")]
        for block in split_blocks(region)
    )


def distances_to(
    grid: list[str], target: tuple[int, int]
) -> dict[tuple[int, int], int]:
    distances = {target: 0}
    positions = {target}
    steps = 0
    while positions:
        steps += 1
        next_positions = set()
        for r, c in positions:
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if grid[nr][nc] != WALL and (nr, nc) not in distances:
                    distances[(nr, nc)] = steps
                    next_positions.add((nr, nc))
        positions = next_positions
    return distances


def move(
    grid: list[str], position: tuple[int, int], direction: tuple[int, int]
) -> tuple[int, int]:
    r, c = position
    dr, dc = direction
    nr, nc = r + dr, c + dc
    return position if grid[nr][nc] == WALL else (nr, nc)


def find_joint_path(region: list[str]) -> int:
    blocks = split_blocks(region)
    start = tuple(find_position(block, "@") for block in blocks)
    end = tuple(find_position(block, "S") for block in blocks)
    distances = [distances_to(block, goal) for block, goal in zip(blocks, end)]

    def estimate(state: tuple) -> int:
        return max(dist[position] for dist, position in zip(distances, state))

    best = {start: 0}
    queue = {estimate(start): [start]}
    bound = estimate(start)
    while True:
        while not queue.get(bound):
            bound += 1
        state = queue[bound].pop()
        steps = best[state]
        if state == end:
            return steps
        if steps + estimate(state) < bound:
            continue
        for direction in DIRECTIONS:
            new_state = tuple(
                move(block, position, direction)
                for block, position in zip(blocks, state)
            )
            if new_state not in best or steps + 1 < best[new_state]:
                best[new_state] = steps + 1
                queue.setdefault(steps + 1 + estimate(new_state), []).append(new_state)


def main() -> None:
    with open("input.txt") as f:
        world = [text.splitlines() for text in f.read().strip().split("\n\n")]

    print(math.prod(find_steps_for_region(region) for region in world))
    print(math.prod(find_joint_path(region) for region in world))


if __name__ == "__main__":
    main()
