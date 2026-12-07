#!/usr/bin/python3 -u

from collections import defaultdict
import sys
sys.path.append('../../lib')
import aocutils  # noqa: E402 F401


def part1(lg: defaultdict[int, list]) -> int:
    corners = [lid for lid, neighbors in lg.items() if len(neighbors) == 2]
    assert len(corners) == 4

    corner_distances = [aocutils.shortest_paths(lg, c)[0] for c in corners]

    # The middle light is the one equidistant from all four corners
    for lid in lg:
        first = corner_distances[0][lid]
        if all(d[lid] == first for d in corner_distances[1:]):
            return lid

    return -1


def part2() -> int:
    return -99


def parse_input(fname: str) -> defaultdict[int, list]:
    lightgraph = defaultdict(list)
    with open(fname) as file:
        for line in file:
            lids = [int(x) for x in line.strip().replace("-", ",").split(",")]
            thislid = lids[0]
            for adjlid in lids[1:]:
                lightgraph[thislid].append((adjlid, 1))
                lightgraph[adjlid].append((thislid, 1))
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
