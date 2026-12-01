#!/usr/bin/python3 -u

from collections import defaultdict
from math import prod


def part1(ids: tuple[int, ...], order_desc=True) -> int:
    counts = defaultdict(int)
    for i in ids:
        counts[i] += 1

    if order_desc:
        target_counts = sorted(set(
            sorted(counts.values(), reverse=True)[:3]), reverse=True)
    else:
        target_counts = sorted(set(sorted(counts.values())[:3]))

    common_ids = []
    for n in target_counts:
        for i in counts:
            if counts[i] == n:
                common_ids.append(i)

    # The logic above accounts for duplicate top count values, although
    # the problem can become ambigous if there are too many IDs per count
    # value. I assume that AoC wouldn't do that...
    return prod(common_ids[:3])


def part2(ids: tuple[int, ...]) -> int:
    return part1(ids, order_desc=False)


def parse_input(fname: str) -> tuple[int, ...]:
    with open(fname) as file:
        return tuple(int(line.rstrip()) for line in file.readlines())


def main():
    input_files = (
        'input/sample_input.txt',
        'input/input.txt',
    )
    for inpf in input_files:
        inp = parse_input(inpf)
        print("Part 1 answer =", part1(inp))
        print("Part 2 answer =", part2(inp))
        print()


if __name__ == '__main__':
    main()
