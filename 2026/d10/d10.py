#!/usr/bin/python3 -u

from collections import deque
import math
import sys
sys.path.append('../../lib')
import dirutils  # noqa: E402
from multiline_record import multiline_file  # noqa: E402


CARDINAL_DIRS = tuple(dirutils.dirvecs[d] for d in ('N', 'S', 'E', 'W'))


class Region:
    def __init__(self, regstr: str):
        self.grid = [list(row) for row in regstr.rstrip().split('\n')]
        self.robot_starts = []
        for r, row in enumerate(self.grid):
            for c, val in enumerate(row):
                if val == '@':
                    self.grid[r][c] = '.'
                    self.robot_starts.append((r, c))

    def show(self) -> None:
        for row in self.grid:
            print(''.join(row))
        print(f'{self.robot_starts=}')
        print('--')


def bfs_shelter_distance(grid: list[list[str]], start: tuple[int, int]) -> int:
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == 'S':
        return 0

    queue: deque[tuple[int, int, int]] = deque([(start[0], start[1], 0)])
    seen = {start}

    while queue:
        r, c, dist = queue.popleft()
        for dr, dc in CARDINAL_DIRS:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols) or (nr, nc) in seen:
                continue
            cell = grid[nr][nc]
            if cell == 'S':
                return dist + 1
            if cell == '.':
                seen.add((nr, nc))
                queue.append((nr, nc, dist + 1))

    raise ValueError(f'No shelter reachable from {start}')


def part1(regions: list[Region]) -> int:
    """
    For this function I'm just doing a simple BFS for each robot to its closest
    shelter. This is not a general-purpose solution for arbitrarily complex
    regions, because it in no way accounts for the "Two robots may not
    simultaneously occupy the same path or shelter" rule. I'm writing this up
    ignoring that rule, and I'll see if it produces the correct answer for my
    specific input. (Update: this worked to get the Part 1 answer.)

    Additionally, this code does not do a bunch of logic-checking on the input,
    because I assume AoC input is well-formed and solvable. So, for example,
    there's no checking for things like non-rectangular grids.
    """
    instruction_counts = []
    for reg in regions:
        g = reg.grid
        ic = 0
        for rs in reg.robot_starts:
            ic += bfs_shelter_distance(g, rs)
        instruction_counts.append(ic)
    return math.prod(instruction_counts)


def part2() -> int:
    return -99


def parse_input(fname: str) -> list[Region]:
    regions = []
    for regstr in multiline_file(fname):
        regions.append(Region(regstr))
    return regions


def main() -> None:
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
