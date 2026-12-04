#!/usr/bin/python3 -u

import itertools
import re


def is_valid_inst(inst: str, barcode: str) -> bool:
    inst_mult = len(barcode) // len(inst) + 1
    inst_expand = inst * inst_mult
    if re.match(barcode.replace('?', '.'), inst_expand):
        return True
    return False


def part1(barcodes: tuple[str, ...]) -> int:
    total_inst = 0
    for b in barcodes:
        colors = set(b.replace('?', ''))
        wildcard = '?' in b
        # special case 1: only zero or one color
        if len(colors) < 2:
            total_inst += 1
            continue
        # special case 2: no wildcards; must be initial substring
        if not wildcard:
            for i in range(1, len(b) + 1):
                if is_valid_inst(b[:i], b):
                    total_inst += i
                    break
            continue
        # now just brute-force the possible instructions
        found = False
        for i in range(1, len(b) + 1):
            for instchars in itertools.product(colors, repeat=i):
                inst = ''.join(instchars)
                if is_valid_inst(inst, b):
                    total_inst += i
                    found = True
                    break
            if found:
                break

    return total_inst


def part2() -> int:
    return -99


def parse_input(fname: str) -> tuple[str, ...]:
    with open(fname) as file:
        return tuple(line.rstrip() for line in file.readlines())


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
