#!/usr/bin/python3 -u

# Note: all position info in this code is 1-based, not 0-based

def part1(seed: str, pstart: int, plength: int) -> str:
    password = []
    for pos in range(pstart, pstart + plength):
        password.append(char_at_position(seed, pos))
    return ''.join(password)


def triangular_number(n: int) -> int:
    if n < 0:
        raise ValueError('n must be non-negative')
    return n * (n + 1) // 2


def positions(seed: str, sn: int) -> tuple[int, int]:
    """Return the beginning and ending positions covered by step number sn.
    sn = "step number"
    """
    if sn < 1:
        raise ValueError('sn must be greater than 0')

    startpos = len(seed) + triangular_number(sn - 1) + 1
    endpos = startpos + sn - 1

    return startpos, endpos


def step_num_for_position(seed: str, pos: int) -> int:
    """Return the step number that 'created' position pos."""
    if pos < 1:
        raise ValueError('pos must be greater than 0')

    if pos <= len(seed):
        return 0

    # binary search
    low = 1
    high = 2
    while pos > positions(seed, high)[1]:
        high *= 1000
    while low < high:
        mid = (low + high) // 2
        _, p2 = positions(seed, mid)
        if pos <= p2:
            high = mid
        else:
            low = mid + 1

    return low


def char_at_position(seed: str, pos: int) -> str:
    curr_pos = pos
    while (sn := step_num_for_position(seed, curr_pos)) > 0:
        p1, p2 = positions(seed, sn)
        offset = curr_pos - p1
        curr_pos = 2 * sn - offset - 1

    return seed[curr_pos - 1]


def part2(seed: str, pstart: int, plength: int) -> str:
    pstart += 100000000000000  # 100 trillion
    return part1(seed, pstart, plength)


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
        print("Part 2 answer =", part2(seed, pstart, plength))
        print()


if __name__ == '__main__':
    main()
