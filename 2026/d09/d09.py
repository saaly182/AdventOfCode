#!/usr/bin/python3 -u

import enum


class Grid:
    class _Link(enum.Enum):
        YES = enum.auto()
        NO = enum.auto()
        UNKNOWN = enum.auto()

    # which sides each shape opens on
    _OPENS = {'|': 'NS', '-': 'EW', 'F': 'SE', '7': 'SW', 'L': 'NE', 'J': 'NW'}

    # direction: (row step, column step, side of the neighbor facing us)
    _STEPS = {'N': (-1, 0, 'S'), 'S': (1, 0, 'N'),
              'E': (0, 1, 'W'), 'W': (0, -1, 'E')}

    def __init__(self, g: tuple[tuple[str], ...]):
        self.grid = [list(row) for row in g]

    def show(self) -> None:
        for row in self.grid:
            print(*row)

    def _connects(self, r: int, c: int, direction: str) -> _Link:
        dr, dc, facing = self._STEPS[direction]
        r, c = r + dr, c + dc

        if not (0 <= r < len(self.grid) and 0 <= c < len(self.grid[0])):
            return self._Link.NO

        tile = self.grid[r][c]
        if tile == '.':
            return self._Link.UNKNOWN

        # '#' isn't in the table, so it opens on no sides
        return (self._Link.YES if facing in self._OPENS.get(tile, '')
                else self._Link.NO)

    def resolve_traces(self) -> None:
        # This method assumes that AoC input is well-formed and logically
        # sound. That is, no AoC input would contain an "impossible" tile.

        update_count = 1  # initial dummy non-zero value

        while update_count > 0:
            update_count = 0
            for r, row in enumerate(self.grid):
                for c, tile in enumerate(row):
                    if tile != '.':
                        continue

                    must_connect = set()
                    cant_connect = set()
                    for direction in 'NSEW':
                        constat = self._connects(r, c, direction)
                        if constat is self._Link.YES:
                            must_connect.add(direction)
                        elif constat is self._Link.NO:
                            cant_connect.add(direction)

                    fits = [trace for trace, opens in self._OPENS.items()
                            if must_connect.issubset(opens)
                            and cant_connect.isdisjoint(opens)]

                    if len(fits) == 1:
                        self.grid[r][c] = fits[0]
                        update_count += 1

    def print_time(self) -> int:
        base_times = {
            '|': 2,
            '-': 3,
            'F': 5,
            '7': 7,
            'L': 11,
            'J': 13,
        }
        t = 0
        for r, row in enumerate(self.grid):
            for c, tile in enumerate(row):
                if tile not in base_times:
                    continue
                t += (base_times[tile] * (1 + r + 1000 * c))
        return t


def part1(grid: tuple[tuple[str], ...]) -> int:
    g = Grid(grid)
    g.resolve_traces()
    return g.print_time()


def part2() -> int:
    return -99


def parse_input(fname: str) -> tuple[tuple[str], ...]:
    with open(fname) as file:
        return tuple(tuple(line.rstrip()) for line in file.readlines())


def main():
    input_files = (
        'input/sample_input_1.txt',
        'input/sample_input_2.txt',
        'input/input.txt',
    )
    for inpf in input_files:
        inp = parse_input(inpf)
        print("Part 1 answer =", part1(inp))
        print("Part 2 answer =", part2())
        print()


if __name__ == '__main__':
    main()
