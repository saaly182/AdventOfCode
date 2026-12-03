#!/usr/bin/python3 -u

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


def part2() -> int:
    return -99


def parse_input(fname: str) -> tuple[tuple, ...]:
    with open(fname) as file:
        return tuple(tuple(line.rstrip()) for line in file.readlines())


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
