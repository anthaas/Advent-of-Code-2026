#!/usr/bin/env python3

INIT_ACC = 2026
OPERATIONS = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "<": lambda x, y: x < y,
    ">": lambda x, y: x > y,
}


def value(token: str, acc: int) -> int:
    return acc if token == "acc" else int(token)


def evaluate(acc: int, instruction: list[str]) -> int:
    if "if" in instruction:
        left, op, right = instruction[-3:]
        if not OPERATIONS[op](value(left, acc), value(right, acc)):
            return acc
    left, op, right = instruction[:3]
    return OPERATIONS[op](value(left, acc), value(right, acc))


def main() -> None:
    with open("input.txt") as f:
        instructions = [line.split()[2:] for line in f if line.strip()]

    acc = INIT_ACC
    for instruction in instructions:
        acc = evaluate(acc, instruction)
    print(acc)


if __name__ == "__main__":
    main()
