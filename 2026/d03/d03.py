#!/usr/bin/python3 -u

import itertools


def part1(treemap: tuple) -> int:
    treecount = 0
    xlen = len(treemap[0])
    ylen = len(treemap)

    for y in range(ylen - 1):
        for x in range(xlen - 1):
            if treemap[y][x] != '#':
                continue
            sqmax = min(xlen - x - 1, ylen - y - 1)
            for sq in range(1, sqmax + 1):
                if (treemap[y + sq][x] == '#'
                        and treemap[y][x + sq] == '#'
                        and treemap[y + sq][x + sq] == '#'):
                    treecount += 1
    return treecount


def part2(treemap: tuple) -> int:
    treecount = 0
    trees = set()
    xlen = len(treemap[0])
    ylen = len(treemap)

    for y in range(ylen):
        for x in range(xlen):
            if treemap[y][x] == '#':
                trees.add((x, y))

    for t1, t2 in itertools.combinations(trees, 2):
        x1, y1 = min(t1, t2)
        x2, y2 = max(t1, t2)
        # Avoid duplicates by only starting with the side
        # where x2 > x1 and y2 >= y1. That is, squares
        # with points in this order:
        #
        #        1
        #      /   \
        #     4     2
        #      \   /
        #        3
        #
        if x2 <= x1 or y2 < y1:
            continue
        # We have points 1 and 2. Check points 3 and 4.
        dx = x2 - x1
        dy = y2 - y1
        x3 = x2 - dy
        y3 = y2 + dx
        x4 = x1 - dy
        y4 = y1 + dx
        if (x3, y3) in trees and (x4, y4) in trees:
            treecount += 1

    return treecount


def parse_input(fname: str) -> tuple[tuple, ...]:
    with open(fname) as file:
        return tuple(tuple(line.rstrip()) for line in file.readlines())


def main():
    input_files = (
        'input/sample_input.txt',
        'input/sample_input_2.txt',
        'input/input.txt',
    )
    for inpf in input_files:
        inp = parse_input(inpf)
        print("Part 1 answer =", part1(inp))
        print("Part 2 answer =", part2(inp))
        print()


if __name__ == '__main__':
    main()
