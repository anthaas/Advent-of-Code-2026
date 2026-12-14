#!/usr/bin/env python3


def find_center(graph: dict[int, set[int]]) -> int:
    remaining = set(graph)
    while len(remaining) > 1:
        boundary = {light for light in remaining if len(graph[light] & remaining) < 4}
        remaining -= boundary
    return remaining.pop()


def main() -> None:
    with open("input.txt") as f:
        lines = [line.strip() for line in f if line.strip()]

    graph = {}
    for line in lines:
        light, others = line.split("-")
        light = int(light)
        for other in map(int, others.split(",")):
            graph.setdefault(light, set()).add(other)
            graph.setdefault(other, set()).add(light)

    center = find_center(graph)
    print(center)


if __name__ == "__main__":
    main()
