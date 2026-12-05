#!/usr/bin/python3 -u

import itertools
import re


class Microwave:
    def __init__(self, buttons: tuple[str, ...]) -> None:
        self.buttons = buttons
        self.display = 0

    def press(self, bnum: int) -> int:
        b = self.buttons[bnum]
        if mo := re.fullmatch(r'\[(\d+)]', b):
            s = mo.group(1)
            self.display = int(str(self.display) + s)
        elif mo := re.fullmatch(r'\[\*(\d+)]', b):
            n = int(mo.group(1))
            self.display *= n
        elif mo := re.fullmatch(r'\[/(\d+)]', b):
            n = int(mo.group(1))
            self.display //= n
        elif mo := re.fullmatch(r'\[(\d+)->(\d+)]', b):
            n1 = mo.group(1)
            n2 = mo.group(2)
            self.display = int(str(self.display).replace(n1, n2))
        elif b == '[oct]':
            self.display = int(oct(self.display)[2:])
        elif b == '[bksp]':
            self.display //= 10
        else:
            raise ValueError(f"Unrecognized button: {b}")

        return self.display


def part1(buttons: tuple[str, ...]) -> int:
    reachable = set()
    m = Microwave(buttons)

    for pcount in range(1, 4):
        for bs in itertools.product(range(len(buttons)), repeat=pcount):
            m.display = 0
            for b in bs:
                m.press(b)
            reachable.add(m.display)

    return sum(reachable)


def part2(buttons: tuple[str, ...]) -> int:
    # just do a DFS from 0
    visited = set()
    stack = [0]
    m = Microwave(buttons)

    while stack:
        node = stack.pop()
        m.display = node
        if node in visited:
            continue
        visited.add(node)

        display_initial = m.display
        for i in range(len(buttons)):
            m.press(i)  # update m.display
            if m.display > 9999:
                m.display = display_initial
            if m.display not in visited:
                stack.append(m.display)
            m.display = display_initial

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
