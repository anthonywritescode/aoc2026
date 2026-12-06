import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def _vec(c1: tuple[int, int], c2: tuple[int, int]) -> tuple[int, int]:
    c1x, c1y = c1
    c2x, c2y = c2
    return c2x - c1x, c2y - c1y


def _rot(vec: tuple[int, int]) -> tuple[int, int]:
    return vec[1], -vec[0]


def _apply(p: tuple[int, int], vec: tuple[int, int]) -> tuple[int, int]:
    px, py = p
    vx, vy = vec
    return px + vx, py + vy


def compute(s: str) -> int:
    coords = support.parse_coords_hash(s)

    seen = set()

    for c1 in coords:
        for c2 in coords:
            if c1 is c2:
                continue

            others = []
            p = c2
            vec = _vec(c1, c2)
            for _ in range(2):
                vec = _rot(vec)
                cand = _apply(p, vec)
                if cand not in coords:
                    break
                else:
                    others.append(cand)
                    p = cand
            else:
                seen.add(frozenset((c1, c2, *others)))

    return len(seen)


INPUT_S = '''\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#'''
EXPECTED = 6
INPUT2_S = '''\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
'''
EXPECTED2 = 6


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
