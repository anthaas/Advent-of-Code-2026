#!/usr/bin/env python3

SYMBOL_VALUES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
CONNECTIONS = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(1, 0), (0, 1)},
    "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
}


def count_empty_positions(grid: list[list[str]]) -> int:
    return sum(row.count(".") for row in grid)


def evaluate(grid: list[list[str]]) -> int:
    dimension = len(grid)
    value = 0
    for i in range(dimension):
        for j in range(dimension):
            value += SYMBOL_VALUES.get(grid[i][j], 0) * (1 + i + j * 1000)
    return value


def shape_for(directions: set[tuple[int, int]]) -> str | None:
    for symbol, connections in CONNECTIONS.items():
        if connections == directions:
            return symbol


def resolve(grid: list[list[str]], i: int, j: int) -> str | None:
    dimension = len(grid)
    required = set()
    possible = set()
    for di, dj in DIRECTIONS:
        ni, nj = i + di, j + dj
        if not (0 <= ni < dimension and 0 <= nj < dimension):
            continue
        neighbor = grid[ni][nj]
        if neighbor == ".":
            possible.add((di, dj))
        elif neighbor in CONNECTIONS and (-di, -dj) in CONNECTIONS[neighbor]:
            required.add((di, dj))
            possible.add((di, dj))

    if len(required) == 2:
        return shape_for(required)
    if len(possible) == 2:
        return shape_for(possible)
    return None


def main() -> None:
    with open("input.txt") as f:
        grid = [list(line.strip()) for line in f if line.strip()]

    dimension = len(grid)
    while True:
        damaged_traces = count_empty_positions(grid)
        for i in range(dimension):
            for j in range(dimension):
                if grid[i][j] == ".":
                    shape = resolve(grid, i, j)
                    if shape is not None:
                        grid[i][j] = shape
        if count_empty_positions(grid) == damaged_traces:
            break

    print(evaluate(grid))


if __name__ == "__main__":
    main()
