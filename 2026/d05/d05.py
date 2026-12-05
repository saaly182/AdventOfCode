#!/usr/bin/python3 -u

from collections.abc import Callable
import itertools

type Op = Callable[[int], int]


def parse_button(b: str) -> Op:
    cmd = b[1:-1]  # strip the brackets
    if cmd == 'oct':
        return lambda d: int(oct(d)[2:])
    if cmd == 'bksp':
        return lambda d: d // 10
    if cmd.isdigit():
        return lambda d: int(str(d) + cmd)
    if cmd.startswith('*'):
        n = int(cmd[1:])
        return lambda d: d * n
    if cmd.startswith('/'):
        n = int(cmd[1:])
        return lambda d: d // n
    if '->' in cmd:
        old, new = cmd.split('->')
        return lambda d: int(str(d).replace(old, new))
    raise ValueError(f"Unrecognized button: {b}")


def part1(buttons: tuple[str, ...]) -> int:
    ops = [parse_button(b) for b in buttons]
    reachable = set()

    for pcount in range(1, 4):
        for seq in itertools.product(ops, repeat=pcount):
            display = 0
            for op in seq:
                display = op(display)
            reachable.add(display)

    return sum(reachable)


def part2(buttons: tuple[str, ...]) -> int:
    ops = [parse_button(b) for b in buttons]
    visited = set()
    stack = [0]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        for op in ops:
            nxt = op(node)
            if nxt <= 9999 and nxt not in visited:
                stack.append(nxt)
    return sum(visited)


def parse_input(fname: str) -> tuple[str, ...]:
    with open(fname) as file:
        return tuple(file.readline().split())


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
