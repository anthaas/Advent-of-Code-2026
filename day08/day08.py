#!/usr/bin/env python3


def main() -> None:
    with open("input.txt") as f:
        text, start, length = (
            line.split(":", 1)[1].strip() for line in f if line.strip()
        )

    start = int(start) - 1
    end = start + int(length)

    step = 1
    while len(text) < end:
        substr = text[step - 1 : 2 * step - 1]
        text += substr[::-1]
        step += 1

    print(text[start:end])


if __name__ == "__main__":
    main()
