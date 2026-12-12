#!/usr/bin/env python3


def evaluate_barcode(barcode: str) -> int:
    for k in range(1, len(barcode) + 1):
        period_found = all(
            len(set(barcode[r::k].replace("?", ""))) < 2 for r in range(k)
        )
        if period_found:
            return k


def main() -> None:
    with open("input.txt") as f:
        barcodes = [line.strip() for line in f if line.strip()]

    print(sum(evaluate_barcode(barcode) for barcode in barcodes))
    print(evaluate_barcode("".join(barcodes)))


if __name__ == "__main__":
    main()
