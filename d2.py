import sys
from pathlib import Path


def parse(data: str):
    lines = data.splitlines()
    return lines[0]


def part1(data):
    total_distance = 0
    colors = "oygbvr"

    for color in data:
        distance = colors.index(color)
        total_distance += distance + 1
        colors = colors[(distance + 1) :] + colors[: (distance + 1)]

    return total_distance


def part2(data):
    color_distances = {
        "r": 6,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    sorted_data = sorted(data, key=lambda x: color_distances[x], reverse=True)
    total_distance = 0
    colors = "oygbvr"

    for color in sorted_data:
        distance = colors.index(color)
        total_distance += distance + 1
        colors = colors[(distance + 1) :] + colors[: (distance + 1)]

    return total_distance



if __name__ == "__main__":
    input_file = (
        Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("d2.txt")
    )
    raw_data = input_file.read_text(encoding="utf-8")

    parsed = parse(raw_data)
    print("Part 1:", part1(parsed))
    print("Part 2:", part2(parsed))
