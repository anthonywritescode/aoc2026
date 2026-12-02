import argparse
import collections
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')
S = 'roygbv'


def _table() -> dict[tuple[str, str], int]:
    ret = {}
    for i, c in enumerate(S):
        for j, o in enumerate(S):
            if j > i:
                ret[(c, o)] = j - i
            else:
                ret[(c, o)] = len(S) - i + j
    return ret


def compute(s: str) -> int:
    table = _table()

    ctr = collections.Counter(s.strip())

    ret = 0
    prev = 'r'
    while ctr:
        if prev in ctr:
            ret += 6 * ctr.pop(prev)
        else:
            target = max(ctr, key=lambda c: table[prev, c])
            ret += table[(prev, target)]
            ret += 6 * (ctr.pop(target) - 1)
            prev = target

    return ret


INPUT_S = '''\
rybryb
'''
EXPECTED = 32


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S, EXPECTED),
        ('vrvbvg', 33),
        ('groovyyoyo', 55),
        ('roygbvroygbvroygbv', 103),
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
