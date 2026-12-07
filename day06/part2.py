import argparse
import collections
import copy
import math
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(
        s: str, *,
        coords: tuple[
            tuple[int, int],
            tuple[int, int],
            tuple[int, int],
        ] = ((47, 30), (29, 59), (56, 35)),
        target: str = '2026',
) -> str:
    graph = collections.defaultdict(set)
    for line in s.splitlines():
        n, rest = line.split('-')
        for other in rest.split(','):
            graph[n].add(other)
            graph[other].add(n)

    orig = copy.deepcopy(graph)

    def _corners_edges() -> tuple[set[str], set[str]]:
        corners = set()
        edges = set()
        for k, v in graph.items():
            if len(v) == 2:
                corners.add(k)
            elif len(v) == 3:
                edges.add(k)
        return corners, edges

    positions = {}

    def _del(p: str) -> None:
        victims = graph.pop(p)
        for victim in victims:
            if victim in graph:
                graph[victim].remove(p)

    def _do_ring(
            corners: set[str],
            edges: set[str],
            prevstart: tuple[int, int],
            corner: str,
            start: str,
            end: str,
    ) -> None:
        positions[corner] = pos = support.Direction4.DOWN.apply(*prevstart)

        direction = support.Direction4.RIGHT
        positions[start] = pos = direction.apply(*pos)

        ring = (corners | edges) - {corner, start}

        current = start
        while current != end:
            if current in corners:
                direction = direction.cw
            pos = direction.apply(*pos)
            current, = graph[current] & ring
            ring.discard(current)
            positions[current] = pos

        for corner in corners:
            _del(corner)

        for edge in edges:
            _del(edge)

    # process the first ring separately
    corners, edges = _corners_edges()
    corner = min(corners)
    start = min(graph[corner])
    startnext, = graph[start] & (corners | edges) - {corner}
    end = max(graph[corner])

    _do_ring(corners, edges, (0, -1), corner, start, end)

    while len(graph) != 1:
        corners, edges = _corners_edges()

        prevstart = positions[start]

        ring = (corners | edges)
        corner, = orig[start] & orig[end] & ring
        start, = orig[startnext] & graph[corner] & ring
        startnext, = graph[start] & ring - {corner}
        end, = graph[corner] & ring - {start}

        _do_ring(corners, edges, prevstart, corner, start, end)

    center, = graph
    positions[center] = support.Direction4.DOWN.apply(*positions[start])

    actual = dict(zip(('1', '2', '3'), coords))
    size = math.isqrt(len(orig))

    def _fixup(p1: str, p2: str) -> None:
        p1rx, p1ry = actual[p1]
        p2rx, p2ry = actual[p2]

        p1fx, p1fy = positions[p1]
        p2fx, p2fy = positions[p2]

        rdx = p1rx - p2rx
        rdy = p1ry - p2ry

        fdx = p1fx - p2fx
        fdy = p1fy - p2fy

        if (rdx, rdy) == (fdx, fdy):  # already aligned!
            return
        elif abs(rdx) == abs(fdx) and abs(rdy) == abs(fdy):  # mirroring
            if rdx == -fdx:
                # mirror across x
                for k, (x, y) in positions.items():
                    positions[k] = (size - x), y
            if rdy == -fdy:
                # mirror across y
                for k, (x, y) in positions.items():
                    positions[k] = x, (size - y)
        else:
            assert abs(rdx) == abs(fdy) and abs(rdy) == abs(fdx)
            for k, (x, y) in positions.items():
                positions[k] = y, -x

    for _ in range(2):  # might need to mirror after rotate
        _fixup('1', '2')
        _fixup('2', '3')

    dx = actual['1'][0] - positions['1'][0]
    dy = actual['1'][1] - positions['1'][1]
    for k, (x, y) in positions.items():
        positions[k] = (x + dx, y + dy)

    return ','.join(str(i) for i in positions[target])


INPUT_S = '''\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
'''
EXPECTED = '12,22'


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S, EXPECTED),
    ),
)
def test(input_s: str, expected: int) -> None:
    ret = compute(
        input_s,
        coords=((11, 20), (10, 22), (12, 20)),
        target='7',
    )
    assert ret == expected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('data_file', nargs='?', default=INPUT_TXT)
    args = parser.parse_args()

    with open(args.data_file) as f, support.timing():
        print(compute(f.read()))

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
