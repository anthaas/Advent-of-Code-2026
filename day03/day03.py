#!/usr/bin/env python3


def count_squares(grid: list[str], rotation: bool) -> int:
    dimension = len(grid)
    square_count = 0

    for i in range(dimension):
        for j in range(dimension):
            if grid[i][j] == "#":
                for d in range(1, min(dimension - i, dimension - j)):
                    if grid[i][j + d] == grid[i + d][j] == grid[i + d][j + d] == "#":
                        square_count += 1
            if rotation:
                for d in range(2, min(dimension - i, dimension - j)):
                    for r in range(1, d):
                        if (
                            grid[i][j + r]
                            == grid[i + r][j + d]
                            == grid[i + d][j + d - r]
                            == grid[i + d - r][j]
                            == "#"
                        ):
                            square_count += 1

    return square_count


def main() -> None:
    with open("input.txt") as f:
        grid = [line.strip() for line in f if line.strip()]

    print(count_squares(grid, False))
    print(count_squares(grid, True))


if __name__ == "__main__":
    main()
