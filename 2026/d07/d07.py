#!/usr/bin/python3 -u

import enum
import re


class RuleType(enum.Enum):
    ASSIGN = 1
    OFFSET = 2
    BETWEEN = 3


def locate(node: str, rules: dict) -> tuple[int, int]:
    match rules[node]:
        case (RuleType.ASSIGN, x, y):
            return x, y
        case (RuleType.OFFSET, xoff, yoff, base):
            x, y = locate(base, rules)
            return x + xoff, y + yoff
        case (RuleType.BETWEEN, node1, node2):
            x1, y1 = locate(node1, rules)
            x2, y2 = locate(node2, rules)
            return (x1 + x2) // 2, (y1 + y2) // 2
        case rule:
            raise ValueError(f"Invalid rule: {rule}")


def part1(rules: dict) -> tuple[int, int]:
    return locate('SHOVEL', rules)


def part2() -> int:
    return -99


def parse_input(fname: str) -> dict:
    rules = {}
    with open(fname) as file:
        for line in file:
            line = line.strip()
            if mo := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
                rules[mo[1]] = (RuleType.ASSIGN, int(mo[2]), int(mo[3]))
            elif mo := re.fullmatch(
                    r"([A-Z]+) is ([-+]?\d+),([-+]?\d+) from ([A-Z]+)", line):
                rules[mo[1]] = (RuleType.OFFSET, int(mo[2]), int(mo[3]), mo[4])
            elif mo := re.fullmatch(
                    r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
                rules[mo[1]] = (RuleType.BETWEEN, mo[2], mo[3])
            else:
                raise ValueError(f"Invalid input: {line}")

    return rules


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
