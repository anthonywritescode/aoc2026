import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def _table() -> dict[tuple[str, str], int]:
    ret = {}
    s = 'roygbv'
    for i, c in enumerate(s):
        for j, o in enumerate(s):
            if j > i:
                ret[(c, o)] = j - i
            else:
                ret[(c, o)] = len(s) - i + j
    return ret


def compute(s: str) -> int:
    table = _table()

    s = s.strip()

    ret = 0
    prev = 'r'
    for c in s:
        ret += table[(prev, c)]
        prev = c
    return ret


INPUT_S = '''\
obbvb
'''
EXPECTED = 16


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S, EXPECTED),
        ('roygbv', 11),
        ('vbgyor', 30),
        ('vvvvvv', 35),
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
