#!/usr/bin/env python3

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


def run(init_acc: int, instructions: list[list[str]]) -> int:
    acc = init_acc
    for instruction in instructions:
        acc = evaluate(acc, instruction)
    return acc


def main() -> None:
    with open("input.txt") as f:
        instructions = [line.split()[2:] for line in f if line.strip()]

    print(run(2026, instructions))


if __name__ == "__main__":
    main()
