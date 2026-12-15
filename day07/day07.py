#!/usr/bin/env python3

import numpy as np


class Status:
    RESOLVED = "RESOLVED"
    RELATIVE = "RELATIVE"
    BETWEEN = "BETWEEN"


class Location:
    def __init__(self, line: str):
        parts = line.split(" ")
        self.label = parts[0]
        self.status = None
        self.relative_label = None
        self.between_labels = None
        self.x = 0
        self.y = 0
        if "at" in parts:
            self.status = Status.RESOLVED
            x, y = parts[-1].split(",")
            self.x, self.y = int(x), int(y)
        elif "from" in parts:
            self.status = Status.RELATIVE
            self.relative_label = parts[-1]
            x, y = parts[2].split(",")
            self.x, self.y = int(x), int(y)
        elif "between" in parts:
            self.status = Status.BETWEEN
            self.between_labels = (parts[-3], parts[-1])

    def move(self, relative: "Location") -> None:
        self.x += relative.x
        self.y += relative.y
        self.status = Status.RESOLVED

    def set_between(self, a: "Location", b: "Location") -> None:
        self.x = (a.x + b.x) // 2
        self.y = (a.y + b.y) // 2
        self.status = Status.RESOLVED

    def __str__(self) -> str:
        if self.status == Status.RESOLVED:
            return f"{self.label} is resolved at [{self.x},{self.y}]"
        elif self.status == Status.BETWEEN:
            return f"{self.label} is between {self.between_labels[0]} and {self.between_labels[1]}"
        elif self.status == Status.RELATIVE:
            return (
                f"{self.label} is relative [{self.x},{self.y}] to {self.relative_label}"
            )
        else:
            return "Unknown Location status"


def find_location(wanted_location: str, definitions: list[Location]) -> None:
    locations = {loc.label: loc for loc in definitions}

    while locations[wanted_location].status != Status.RESOLVED:
        progress = False
        for loc in locations.values():
            if loc.status == Status.RELATIVE:
                relative = locations.get(loc.relative_label)
                if relative is None:
                    continue
                if relative.status == Status.RESOLVED:
                    loc.move(relative)
                    progress = True
            elif loc.status == Status.BETWEEN:
                a, b = (locations.get(label) for label in loc.between_labels)
                if a is None or b is None:
                    continue
                if a.status == Status.RESOLVED and b.status == Status.RESOLVED:
                    loc.set_between(a, b)
                    progress = True
        if not progress:
            print(f"unable to solve {wanted_location}")
            return

    print(locations[wanted_location])


def solve_positions(definitions: list[Location]) -> dict[str, np.ndarray]:
    labels = set()
    for loc in definitions:
        labels.add(loc.label)
        if loc.status == Status.RELATIVE:
            labels.add(loc.relative_label)
        elif loc.status == Status.BETWEEN:
            labels.update(loc.between_labels)
    index = {label: i for i, label in enumerate(labels)}

    A = np.zeros((len(definitions), len(index)))
    B = np.zeros((len(definitions), 2))  # columns for x and y
    for row, loc in enumerate(definitions):
        if loc.status == Status.RESOLVED:
            # A = (x, y)
            A[row, index[loc.label]] = 1
            B[row] = loc.x, loc.y
        elif loc.status == Status.RELATIVE:
            # A - B = (dx, dy)
            A[row, index[loc.label]] += 1
            A[row, index[loc.relative_label]] -= 1
            B[row] = loc.x, loc.y
        elif loc.status == Status.BETWEEN:
            # 2A - B - C = 0
            A[row, index[loc.label]] += 2
            for label in loc.between_labels:
                A[row, index[label]] -= 1

    solution = np.linalg.lstsq(A, B, rcond=None)[0]
    return {label: solution[i] for label, i in index.items()}


def load(path: str) -> list[Location]:
    with open(path) as f:
        return [Location(line.strip()) for line in f if line.strip()]


def main() -> None:
    find_location("SHOVEL", load("input.txt"))

    values = solve_positions(load("input.txt"))
    x, y = values["X"]
    print(f"X is at [{round(x)},{round(y)}]")


if __name__ == "__main__":
    main()
