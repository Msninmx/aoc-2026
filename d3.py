import sys
from pathlib import Path


def parse(data: str):
    grid = [line for line in data.splitlines()]
    return grid


def part1(data):
    h = len(data)
    w = len(data[0])

    squares = 0
    for x1, row in enumerate(data):
        for y1 in range(len(row)):
            if data[x1][y1] == "#":
                for y2 in range(y1 + 1, w):
                    if data[x1][y2] == "#":
                        if (y2 - y1) < (h - x1):
                            if (
                                data[x1 + (y2 - y1)][y1 + (y2 - y1)] == "#"
                                and data[x1 + (y2 - y1)][y1] == "#"
                            ):
                                squares += 1

    return squares


def part2(data):
    pass


if __name__ == "__main__":
    input_file = (
        Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("d3.txt")
    )
    raw_data = input_file.read_text(encoding="utf-8")

    parsed = parse(raw_data)
    print("Part 1:", part1(parsed))
    print("Part 2:", part2(parsed))
