import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(s: str) -> int:
    coords = support.parse_coords_hash(s)
    bx, by = support.bounds(coords)

    n = 0
    for px, py in coords:
        dmax = min(bx.max - px, by.max - py)
        for d in range(1, dmax + 1):
            if (
                (px, py + d) in coords and
                (px + d, py) in coords and
                (px + d, py + d) in coords
            ):
                n += 1

    return n


INPUT_S = '''\
#.#.#
.....
#.#.#
.....
#.#.#
'''
EXPECTED = 5
INPUT2_S = '''\
#####
#####
#####
#####
#####
'''
EXPECTED2 = 30


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S, EXPECTED),
        (INPUT2_S, EXPECTED2),
    ),
)
def test(input_s: str, expected: int) -> None:
    assert compute(input_s) == expected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('data_file', nargs='?', default=INPUT_TXT)
    args = parser.parse_args()

    with open(args.data_file) as f, support.timing():
        print(compute(f.read()))

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
