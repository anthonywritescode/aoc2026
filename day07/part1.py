import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(s: str) -> str:
    positions = {}
    relative = {}
    between = {}

    for line in s.splitlines():
        if 'is at' in line:
            target, rest = line.split(' is at ')
            pxs, pys = rest.split(',')
            positions[target] = int(pxs), int(pys)
        elif ' from ' in line:
            target, rest = line.split(' is ')
            rest, src = rest.split(' from ')
            pxs, pys = rest.split(',')
            relative[target] = (src, int(pxs), int(pys))
        else:
            target, rest = line.split(' is between ')
            src1, src2 = rest.split(' and ')
            between[target] = (src1, src2)

    while 'SHOVEL' not in positions:
        for k, (src, dx, dy) in relative.items():
            if src in positions:
                srcx, srcy = positions[src]
                positions[k] = srcx + dx, srcy + dy
                del relative[k]
                break

        for k, (src1, src2) in between.items():
            if src1 in positions and src2 in positions:
                p1x, p1y = positions[src1]
                p2x, p2y = positions[src2]
                positions[k] = (p1x + p2x) // 2, (p1y + p2y) // 2
                del between[k]
                break

    return ','.join(str(i) for i in positions['SHOVEL'])


INPUT_S = '''\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
'''
EXPECTED = '10185,13797'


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
