import sys
from pathlib import Path


def parse(data: str):
    return [int(x) for x in data.strip().splitlines()]


def part1(data):
    counter = {}
    for num in data:
        if num not in counter:
            counter[num] = 1
        else:
            counter[num] += 1

    highest_frequencies = sorted(counter.values(), reverse=True)[0:3]
    total = 1
    for key, value in counter.items():
        if value in highest_frequencies:
            total *= key
            highest_frequencies.remove(value)
    return total


def part2(data):
    counter = {}
    for num in data:
        if num not in counter:
            counter[num] = 1
        else:
            counter[num] += 1

    lowest_frequencies = sorted(counter.values())[0:3]
    total = 1
    for key, value in counter.items():
        if value in lowest_frequencies:
            total *= key
            lowest_frequencies.remove(value)
    return total


if __name__ == "__main__":
    input_file = (
        Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("d1.txt")
    )
    raw_data = input_file.read_text(encoding="utf-8")

    parsed = parse(raw_data)
    print("Part 1:", part1(parsed))
    print("Part 2:", part2(parsed))
