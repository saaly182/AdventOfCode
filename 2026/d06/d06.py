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


def grid_init(lg: defaultdict[int, list]) -> list[list[int]]:
    """Return a 2d list representing the grid of lights.
    Corners and the first and last rows will be filled in with the correct
    light IDs. This approach uses the fact that the edges of the grid consist
    of the short paths between corners. Corner arrangement:
    A..B
    ....
    C..D
    """
    corners = [lid for lid, neighbors in lg.items() if len(neighbors) == 2]
    assert len(corners) == 4

    # artibrarily place one corner at (0, 0) and then fix the remaining corners
    cornerA = corners[0]
    dist, prev = aocutils.shortest_paths(lg, cornerA)
    ds = sorted([(key, dist[key]) for key in corners[1:]], key=lambda x: x[1])
    cornerB = ds[0][0]
    cornerC = ds[1][0]
    cornerD = ds[2][0]

    # create the grid and place the four corners
    grid_rows = dist[cornerC] + 1
    grid_cols = dist[cornerB] + 1
    grid = [[-1] * grid_cols for _ in range(grid_rows)]
    grid[0][0] = cornerA
    grid[0][grid_cols - 1] = cornerB
    grid[grid_rows - 1][0] = cornerC
    grid[grid_rows - 1][grid_cols - 1] = cornerD

    # fill in the first row
    lid = cornerB
    col = grid_cols - 2
    while col > 0:
        plid = prev[lid]
        grid[0][col] = plid
        lid = plid
        col -= 1

    # fill in the last row
    dist, prev = aocutils.shortest_paths(lg, cornerC)
    lid = cornerD
    col = grid_cols - 2
    while col > 0:
        plid = prev[lid]
        grid[grid_rows - 1][col] = plid
        lid = plid
        col -= 1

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

        dr, dc = r1 - 30, c1 - 47
        if r2 - dr == 59 and c2 - dc == 29 and r3 - dr == 35 and c3 - dc == 56:
            return testgrid, dc, dr

    return [[-1]], -1, -1


def part2(lg: defaultdict[int, list]) -> tuple[int, int]:
    if 2026 not in lg:
        # only process part2() on the full problem input, not the sample input
        return -555

    grid = grid_init(lg)

    # fill in the grid's vertical columns using shortest path info.
    rows = len(grid)
    for col, lid_top in enumerate(grid[0]):
        dist, prev = aocutils.shortest_paths(lg, lid_top)
        lid_bottom = grid[rows - 1][col]
        lid = lid_bottom
        row = rows - 2
        while row > 0:
            plid = prev[lid]
            grid[row][col] = plid
            lid = plid
            row -= 1

    # now orient the grid properly according the puzzle rules
    grid, xoff, yoff = grid_orient(grid)
    y, x = lid_coords(2026, grid)

    return x - xoff, y - yoff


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
