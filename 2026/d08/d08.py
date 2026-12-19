#!/usr/bin/python3 -u

def part1(seed: str, pstart: int, plength: int) -> str:
    s = seed
    needed_len = pstart + plength - 1

    n = 1
    while len(s) < needed_len:
        next_fragment = ''.join(reversed(s[n - 1:2 * n - 1]))
        s += next_fragment
        n += 1

    password = s[pstart - 1:pstart - 1 + plength]
    return password


def part2() -> int:
    return -99


def parse_input(fname: str) -> tuple[str, int, int]:
    s1 = 'Seed: '
    s2 = 'Password start: '
    s3 = 'Password length: '
    with open(fname) as file:
        for line in file:
            line = line.strip()
            if line.startswith(s1):
                seed = line[len(s1):]
            elif line.startswith(s2):
                pstart = int(line[len(s2):])
            elif line.startswith(s3):
                plength = int(line[len(s3):])
            else:
                raise ValueError(f'Invalid input: {line}')
    return seed, pstart, plength


def main():
    input_files = (
        'input/sample_input.txt',
        'input/input.txt',
    )
    for inpf in input_files:
        seed, pstart, plength = parse_input(inpf)
        print("Part 1 answer =", part1(seed, pstart, plength))
        # print("Part 2 answer =", part2())
        print()


if __name__ == '__main__':
    main()
