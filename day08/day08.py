#!/usr/bin/env python3


def char_at(text: str, p: int) -> str:
    if p < len(text):
        return text[p]
    step = 1
    while len(text) + step * (step + 1) // 2 <= p:
        step += 1
    offset = p - (len(text) + (step - 1) * step // 2)
    return char_at(text, 2 * step - 2 - offset)


def password(text: str, start: int, length: int) -> str:
    return "".join(char_at(text, p) for p in range(start, start + length))


def main() -> None:
    with open("input.txt") as f:
        text, start, length = (
            line.split(":", 1)[1].strip() for line in f if line.strip()
        )

    start = int(start) - 1
    length = int(length)
    print(password(text, start, length))
    print(password(text, start + 100000000000000, length))


if __name__ == "__main__":
    main()
