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


def path_between(lg: defaultdict[int, list], start: int, end: int) -> list[int]:
    """Light IDs along the shortest path from start to end, inclusive."""
    _, prev = aocutils.shortest_paths(lg, start)
    path = [end]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return path[::-1]


def grid_init(lg: defaultdict[int, list]) -> list[list[int]]:
    """Return a 2d list representing the grid of lights.
    This takes care of "solving" the grid by placing the lights in the correct
    position. It achieves this by using the shortest_path algorithm to fill in
    the top and bottom rows after finding and orienting the four corners. From
    there it fills in the vertical columns.
    Corner arrangement:
    A..B
    ....
    C..D
    """
    corners = [lid for lid, neighbors in lg.items() if len(neighbors) == 2]
    assert len(corners) == 4

    # arbitrarily place one corner at (0, 0) and then fix the remaining corners
    cornerA = corners[0]
    dist, _ = aocutils.shortest_paths(lg, cornerA)
    ds = sorted([(key, dist[key]) for key in corners[1:]], key=lambda x: x[1])
    cornerB = ds[0][0]
    cornerC = ds[1][0]
    cornerD = ds[2][0]

    top = path_between(lg, cornerA, cornerB)
    bottom = path_between(lg, cornerC, cornerD)
    columns = [path_between(lg, t, b) for t, b in zip(top, bottom)]
    grid = [list(row) for row in zip(*columns)]  # transpose columns into rows

    return grid


def lid_coords(targetlid: int, grid: list[list[int]]) -> tuple[int, int]:
    for r, row in enumerate(grid):
        for c, lid in enumerate(row):
            if lid == targetlid:
                return r, c
    return -1, -1


def grid_orient(grid: list[list[int]]) -> tuple[list[list[int]], int, int]:
    # translate, flip, and rotate the grid until these are all true:
    # The light with ID 1 goes at coordinates 47,30.
    # The light with ID 2 goes at coordinates 29,59.
    # The light with ID 3 goes at coordinates 56,35.

    testgrid = [row[:] for row in grid]
    for attempt in range(8):
        if attempt == 4:
            testgrid.reverse()  # flip

        testgrid = list(aocutils.rotate_2darray(testgrid))  # 90 degrees cw

        r1, c1 = lid_coords(1, testgrid)
        r2, c2 = lid_coords(2, testgrid)
        r3, c3 = lid_coords(3, testgrid)

        dr, dc = 30 - r1, 47 - c1
        if r2 + dr == 59 and c2 + dc == 29 and r3 + dr == 35 and c3 + dc == 56:
            return testgrid, dr, dc

    raise ValueError("no orientation fits")


def part2(lg: defaultdict[int, list]) -> tuple[int, int] | None:
    if 2026 not in lg:
        # only process part2() on the full problem input, not the sample input
        return None

    grid = grid_init(lg)

    # now orient the grid properly according the puzzle rules
    grid, dr, dc = grid_orient(grid)
    r, c = lid_coords(2026, grid)

    return c + dc, r + dr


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
        print("Part 2 answer =", part2(inp))
        print()


if __name__ == '__main__':
    main()
