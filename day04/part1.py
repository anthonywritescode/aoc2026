import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def _work(s: str) -> int:
    for i in range(1, len(s) + 1):
        k = ['?'] * i
        for n in range(0, (len(s) + i - 1) // i):
            ok = False
            for j, (c1, c2) in enumerate(zip(k, s[n * i:])):
                if c1 == '?':
                    if c2 != '?':
                        k[j] = c2
                elif c2 != '?' and c1 != c2:
                    break
            else:
                ok = True
            if not ok:
                break
        else:
            return i

    raise AssertionError('unreachable')


def compute(s: str) -> int:
    return sum(_work(line) for line in s.splitlines())


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        ('rgbrgbrgbr', 3),
        ('o??v???y', 5),
        ('??bg?v??', 4),
        ('??b?????', 1),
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
