"""Measure a closed route from projected integer coordinates."""

import argparse
from math import isqrt


def distance_hundredths(left, right):
    scaled_square = 10_000 * ((left[0] - right[0]) ** 2 + (left[1] - right[1]) ** 2)
    floor = isqrt(scaled_square)
    return floor + (4 * scaled_square >= (2 * floor + 1) ** 2)


def point(value):
    try:
        x, y = value.split(",")
        return int(x), int(y)
    except ValueError as error:
        raise argparse.ArgumentTypeError(f"Use signed integer pairs such as 3,4: {value!r}") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("points", type=point, nargs="+", help="Depot first, followed by ordered stops")
    args = parser.parse_args()
    if len(args.points) < 2:
        parser.error("Provide a depot and at least one stop")
    closed_path = args.points + [args.points[0]]
    length = sum(distance_hundredths(a, b) for a, b in zip(closed_path, closed_path[1:]))
    print(f"{length // 100}.{length % 100:02d}")


if __name__ == "__main__":
    main()
