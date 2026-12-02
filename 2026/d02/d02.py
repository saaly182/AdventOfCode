#!/usr/bin/python3 -u

import collections
import itertools


def make_distance_map(waypoints_pattern: str) -> dict:
    dm = {}
    wp = waypoints_pattern * 2
    for p1, p2 in itertools.product(set(waypoints_pattern), repeat=2):
        idx1 = wp.find(p1)
        idx2 = wp.find(p2, idx1 + 1)
        dm[(p1, p2)] = idx2 - idx1
    return dm


def make_greedy_map(waypoints_pattern: str) -> dict:
    # Create a dict that maps a waypoint to a tuple of other waypoints
    # ordered by distance (desc).
    gm = {}
    wp = waypoints_pattern * 2
    # find the six chars ending in the 2nd instance of p and reverse it
    for p in set(waypoints_pattern):
        idx1 = wp.find(p)
        idx2 = wp.find(p, idx1 + 1)
        gm[p] = tuple(reversed(wp[idx1 + 1:idx2 + 1]))
    return gm


def part1(program: str) -> int:
    waypoints_pattern = 'roygbv'
    dm = make_distance_map(waypoints_pattern)
    dist = 0
    p1 = 'r'
    for p2 in program:
        dist += dm[(p1, p2)]
        p1 = p2
    return dist


def part2(program: str) -> int:
    waypoints_pattern = 'roygbv'
    gm = make_greedy_map(waypoints_pattern)
    new_program = []
    pcounts = collections.Counter(program)

    wp = 'r'
    nwp = None
    while pcounts.total() > 0:
        for nwp in gm[wp]:
            if pcounts[nwp] > 0:
                new_program.append(nwp)
                pcounts[nwp] -= 1
                break
        wp = nwp

    dist = part1(''.join(new_program))
    return dist


def parse_input(fname: str) -> str:
    with open(fname) as file:
        return file.readline().rstrip()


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
