#!/usr/bin/python3 -u

from collections import defaultdict
import sys
sys.path.append('../../lib')
import aocutils  # noqa: E402 F401


def part1(lg: defaultdict[int, list]) -> int:
    corners = []
    for lid in lg:
        if len(lg[lid]) == 2:
            corners.append(lid)
    assert len(corners) == 4

    corner_distances = []
    for c in corners:
        d = aocutils.shortest_paths(lg, c)[0]
        corner_distances.append(d)

    # The middle light is the one equidistant from all four corners
    middle_lid = -1
    for lid in lg:
        if (corner_distances[0][lid] == corner_distances[1][lid]
                == corner_distances[2][lid] == corner_distances[3][lid]):
            middle_lid = lid
            break

    return middle_lid


def part2() -> int:
    return -99


def parse_input(fname: str) -> defaultdict[int, list]:
    lightgraph = defaultdict(list)
    with open(fname) as file:
        for line in file:
            lids = [int(x) for x in line.strip().replace("-", ",").split(",")]
            a = lids[0]
            b = lids[1:]
            for adjlid in b:
                lightgraph[a].append((adjlid, 1))
                lightgraph[adjlid].append((a, 1))
    return lightgraph


def main():
    input_files = (
        'input/sample_input.txt',
        'input/input.txt',
    )
    for inpf in input_files:
        inp = parse_input(inpf)
        print("Part 1 answer =", part1(inp))
        print("Part 2 answer =", part2())
        print()


if __name__ == '__main__':
    main()
