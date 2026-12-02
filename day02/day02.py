#!/usr/bin/env python3


def calculate_distance(input: str) -> int:
    waypoints = "roygbv"
    distance = 0
    for ch in input:
        distance += 1
        while ch != waypoints[distance % len(waypoints)]:
            distance += 1
    return distance


def main() -> None:
    with open("input.txt") as f:
        program = f.read().strip()

    print(calculate_distance(program))

    sorted_program = "".join(sorted(program, key="rvbgyo".index))
    print(calculate_distance(sorted_program))


if __name__ == "__main__":
    main()
