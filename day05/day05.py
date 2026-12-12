#!/usr/bin/env python3


MAX_DIGITS = 4


def press(display: str, button: str) -> str:
    if button == "bksp":
        result = display[:-1] or "0"
    elif button == "oct":
        result = format(int(display), "o")
    elif "->" in button:
        old, new = button.split("->")
        result = display.replace(old, new)
    elif "/" in button:
        result = str(int(display) // int(button[1:]))
    elif "*" in button:
        result = str(int(display) * int(button[1:]))
    else:
        result = display + button

    result = str(int(result))
    return display if len(result) > MAX_DIGITS else result


def pressess(buttons: list[str], presses: int) -> set[str]:
    displays = {"0"}
    for _ in range(presses):
        displays = {
            press(display, button) for display in displays for button in buttons
        }
    return displays


def main() -> None:
    with open("input.txt") as f:
        buttons = [x[1:-1] for x in f.read().split()]

    results = {int(display) for display in pressess(buttons, 3)}
    print(sum(results))

    results = {int(display) for display in pressess(buttons, 100)}
    print(sum(results))


if __name__ == "__main__":
    main()
