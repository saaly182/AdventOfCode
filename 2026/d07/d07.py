#!/usr/bin/python3 -u

import dataclasses
import enum
from fractions import Fraction
import re


class RuleType(enum.Enum):
    ASSIGN = 1
    OFFSET = 2
    BETWEEN = 3


@dataclasses.dataclass
class Row:
    coeffs: dict[str, Fraction]
    rhs: tuple[Fraction, Fraction]

    def scale(self, factor: Fraction) -> None:
        """Multiply the whole equation by factor
        (used to normalize the pivot row)."""
        self.coeffs = {v: k * factor for v, k in self.coeffs.items()}
        self.rhs = (self.rhs[0] * factor, self.rhs[1] * factor)

    def add_scaled(self, other: Row, factor: Fraction) -> None:
        """self += factor * other  (coefficients and both rhs values)."""
        for v, k in other.coeffs.items():
            new = self.coeffs.get(v, 0) + factor * k
            if new == 0:
                # drop exact zeros so len(coeffs) stays meaningful
                self.coeffs.pop(v, None)
            else:
                self.coeffs[v] = new
        self.rhs = (self.rhs[0] + factor * other.rhs[0],
                    self.rhs[1] + factor * other.rhs[1])


class GaussianSolver:
    def __init__(self) -> None:
        self._rows: list[Row] = []
        self._solve_lock = False

    def add_equation(self,
                     coeffs: dict[str, Fraction],
                     rhs: tuple[Fraction, Fraction]) -> None:
        if self._solve_lock:
            raise RuntimeError("Cannot add equations after solving")

        row = Row(
            coeffs={v: Fraction(k) for v, k in coeffs.items() if k != 0},
            rhs=(Fraction(rhs[0]), Fraction(rhs[1])),
        )
        self._rows.append(row)

    def solve(self) -> dict[str, tuple[Fraction, Fraction]]:
        self._solve_lock = True

        # optimization
        self._rows.sort(key=lambda r: len(r.coeffs))

        # convert to reduced row echelon form
        for pivot in self._rows:
            if len(pivot.coeffs) == 0:
                assert pivot.rhs == (0, 0)
                continue

            pv = next(iter(pivot.coeffs))
            pivot.scale(1 / pivot.coeffs[pv])

            for row in self._rows:
                if row is pivot or pv not in row.coeffs:
                    continue
                row.add_scaled(pivot, -row.coeffs[pv])

        result = {}
        for row in self._rows:
            if len(row.coeffs) == 1:
                ((v, k),) = row.coeffs.items()
                result[v] = (row.rhs[0] / k, row.rhs[1] / k)
        return result


def part1(rules: tuple, target: str) -> tuple[int, int]:
    gs = GaussianSolver()
    for rule in rules:
        match rule[0]:
            case RuleType.ASSIGN:
                node, x, y = rule[1:]
                coeffs = {node: Fraction(1)}
                rhs = (Fraction(x), Fraction(y))
            case RuleType.OFFSET:
                node1, xoff, yoff, node2 = rule[1:]
                coeffs = {node1: Fraction(1), node2: Fraction(-1)}
                rhs = (Fraction(xoff), Fraction(yoff))
            case RuleType.BETWEEN:
                node1, node2, node3 = rule[1:]
                coeffs = {node1: Fraction(2), node2: Fraction(-1),
                          node3: Fraction(-1)}
                rhs = (Fraction(0), Fraction(0))
            case _:
                raise ValueError(f"Invalid rule: {rule}")
        gs.add_equation(coeffs, rhs)

    solved_vars = gs.solve()
    if target in solved_vars:
        xf, yf = solved_vars[target]
        assert xf.denominator == yf.denominator == 1
        return xf.numerator, yf.numerator
    else:
        print(f'"{target}" is not a solved variable')
        return -1, -1


def part2(rules: tuple, target: str) -> tuple[int, int]:
    return part1(rules, target)


def parse_input(fname: str) -> tuple[tuple, ...]:
    rules = []
    with open(fname) as file:
        for line in file:
            line = line.strip()

            if mo := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
                node = mo[1]
                x, y = int(mo[2]), int(mo[3])
                rules.append((RuleType.ASSIGN, node, x, y))

            elif mo := re.fullmatch(
                    r"([A-Z]+) is ([-+]?\d+),([-+]?\d+) from ([A-Z]+)", line):
                node1 = mo[1]
                xoff, yoff = int(mo[2]), int(mo[3])
                node2 = mo[4]
                rules.append((RuleType.OFFSET, node1, xoff, yoff, node2))

            elif mo := re.fullmatch(
                    r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
                node1 = mo[1]
                node2 = mo[2]
                node3 = mo[3]
                rules.append((RuleType.BETWEEN, node1, node2, node3))

            else:
                raise ValueError(f"Invalid input: {line}")

    return tuple(rules)


def main():
    input_files = (
        'input/sample_input.txt',
        'input/input.txt',
    )
    for inpf in input_files:
        inp = parse_input(inpf)
        print("Part 1 answer =", part1(inp, 'SHOVEL'))
        print("Part 2 answer =", part2(inp, 'X'))
        print()


if __name__ == '__main__':
    main()
