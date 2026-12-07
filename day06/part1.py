import argparse
import collections
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(s: str) -> int:
    graph = collections.defaultdict(set)
    for line in s.splitlines():
        n, rest = line.split('-')
        for other in rest.split(','):
            graph[n].add(other)
            graph[other].add(n)

    def _del(p: str) -> None:
        victims = graph.pop(p)
        for victim in victims:
            if victim in graph:
                graph[victim].remove(p)

    while len(graph) != 1:
        corners = set()
        edges = set()
        for k, v in graph.items():
            if len(v) == 2:
                corners.add(k)
            elif len(v) == 3:
                edges.add(k)

        for corner in corners:
            _del(corner)

        for edge in edges:
            _del(edge)

    return int(next(iter(graph)))


INPUT_S = '''\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
'''
EXPECTED = 6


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
