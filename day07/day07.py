#!/usr/bin/env python3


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


def main() -> None:
    with open("input.txt") as f:
        locations = {
            loc.label: loc
            for loc in (Location(line.strip()) for line in f if line.strip())
        }

    wanted_location = "SHOVEL"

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


if __name__ == "__main__":
    main()
