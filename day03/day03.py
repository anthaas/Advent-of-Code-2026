#!/usr/bin/env python3


def count_squares(grid: list[str]) -> int:
    dimension = len(grid)
    square_count = 0

    for i in range(dimension):
        for j in range(dimension):
            if grid[i][j] != "#":
                continue
            for d in range(1, min(dimension - i, dimension - j)):
                if grid[i][j + d] == grid[i + d][j] == grid[i + d][j + d] == "#":
                    square_count += 1

    return square_count


def main() -> None:
    with open("input.txt") as f:
        grid = [line.strip() for line in f if line.strip()]

    print(count_squares(grid))


if __name__ == "__main__":
    main()
