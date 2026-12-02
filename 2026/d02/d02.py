#!/usr/bin/python3 -u

import itertools


def make_distance_map(waypoints_pattern: str) -> dict:
    dm = {}
    wp = waypoints_pattern * 2
    for p1, p2 in itertools.product(set(waypoints_pattern), repeat=2):
        idx1 = wp.find(p1)
        idx2 = wp[idx1 + 1:].find(p2)
        dm[(p1, p2)] = idx2 + 1
    return dm


def part1(program: str) -> int:
    waypoints_pattern = 'roygbv'
    dm = make_distance_map(waypoints_pattern)
    dist = 0
    p1 = 'r'
    for p2 in program:
        dist += dm[(p1, p2)]
        p1 = p2
    return dist


def part2() -> int:
    return -99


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
        print("Part 2 answer =", part2())
        print()


if __name__ == '__main__':
    main()
