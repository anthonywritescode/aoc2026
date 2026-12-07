import argparse
import functools
import os.path
from collections.abc import Callable

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def _oct(n: int) -> int:
    return int(oct(n)[2:])


def _bksp(n: int) -> int:
    return n // 10


def _div(v: int, *, n: int) -> int:
    return v // n


def _mult(v: int, *, n: int) -> int:
    return v * n


def _replace(n: int, *, s1: str, s2: str) -> int:
    return int(str(n).replace(s1, s2))


def _append(v: int, *, n: int) -> int:
    return v * 10 + n


def _parse(s: str) -> list[Callable[[int], int]]:
    ret: list[Callable[[int], int]] = []
    for part in s.split():
        if part == '[oct]':
            ret.append(_oct)
        elif part == '[bksp]':
            ret.append(_bksp)
        elif part.startswith('[/'):
            n = int(part[2:-1])
            ret.append(functools.partial(_div, n=n))
        elif part.startswith('[*'):
            n = int(part[2:-1])
            ret.append(functools.partial(_mult, n=n))
        elif '->' in part:
            s1, s2 = part[1:-1].split('->')
            ret.append(functools.partial(_replace, s1=s1, s2=s2))
        else:
            n = int(part[1:-1])
            ret.append(functools.partial(_append, n=n))
    return ret


def compute(s: str) -> int:
    buttons = _parse(s)

    seen = {0}
    todo = [0]
    while todo:
        n = todo.pop()
        for b in buttons:
            cand = b(n)
            if cand <= 9999 and cand not in seen:
                seen.add(cand)
                todo.append(cand)

    return sum(seen)


INPUT_S = '''\
[9] [*9] [/2] [1->9] [oct] [bksp]
'''
EXPECTED = 35332647


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S, EXPECTED),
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
