"""Plan cuts from equal-length bars using integer millimetres."""

import argparse
from dataclasses import dataclass, field


@dataclass
class Bar:
    remaining: int
    pieces: list = field(default_factory=list)


def plan(stock, pieces, kerf=0):
    """First Fit Decreasing, reserving one kerf per requested piece."""
    pieces = list(pieces)
    if type(stock) is not int or stock <= 0:
        raise ValueError("Дължината на профила трябва да е положително цяло число.")
    if type(kerf) is not int or kerf < 0:
        raise ValueError("Ширината на среза трябва да е цяло число поне 0.")
    if not pieces or any(type(p) is not int or p <= 0 for p in pieces):
        raise ValueError("Задайте поне един детайл с положителна целочислена дължина.")
    if max(pieces) + kerf > stock:
        raise ValueError("Най-дългият детайл със среза надвишава профила.")

    bars = []
    for length in sorted(pieces, reverse=True):
        needed = length + kerf
        for bar in bars:
            if bar.remaining >= needed:
                break
        else:
            bar = Bar(stock)
            bars.append(bar)
        bar.pieces.append(length)
        bar.remaining -= needed
    return bars


def main():
    parser = argparse.ArgumentParser(description="Разкрой на еднакви профили в мм")
    parser.add_argument("stock", type=int, help="Дължина на един профил")
    parser.add_argument("pieces", type=int, nargs="+", help="Дължини на детайлите")
    parser.add_argument("--kerf", type=int, default=0, help="Ширина на среза (по подразбиране 0)")
    args = parser.parse_args()
    try:
        bars = plan(args.stock, args.pieces, args.kerf)
    except ValueError as error:
        parser.error(str(error))

    for number, bar in enumerate(bars, 1):
        lengths = " + ".join(map(str, bar.pieces))
        print(f"Профил {number}: {lengths} мм | остатък {bar.remaining} мм")
    print(f"Профили: {len(bars)} | загуба от срезове: {len(args.pieces) * args.kerf} мм")


if __name__ == "__main__":
    main()
