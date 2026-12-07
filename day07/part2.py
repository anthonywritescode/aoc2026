import argparse
import os.path

import z3

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(s: str) -> str:
    positions = {}
    relative = []
    between = []

    for line in s.splitlines():
        if 'is at' in line:
            target, rest = line.split(' is at ')
            pxs, pys = rest.split(',')
            positions[target] = int(pxs), int(pys)
        elif ' from ' in line:
            target, rest = line.split(' is ')
            rest, src = rest.split(' from ')
            pxs, pys = rest.split(',')
            relative.append((target, src, int(pxs), int(pys)))
        else:
            target, rest = line.split(' is between ')
            src1, src2 = rest.split(' and ')
            between.append((target, src1, src2))

    while True:
        did_work = False
        for i, (k, src, dx, dy) in enumerate(relative):
            if src in positions:
                srcx, srcy = positions[src]
                positions[k] = srcx + dx, srcy + dy
                del relative[i]
                did_work = True
                break

        for i, (k, src1, src2) in enumerate(between):
            if src1 in positions and src2 in positions:
                p1x, p1y = positions[src1]
                p2x, p2y = positions[src2]
                positions[k] = (p1x + p2x) // 2, (p1y + p2y) // 2
                del between[i]
                did_work = True
                break

        if not did_work:
            break

    # lol z3 time
    # yeah it seems "wrong" that these are all "Real" but some things are at
    # non-integer coordinates?!?
    solver = z3.Solver()

    for k, (x, y) in positions.items():
        solver.add(z3.Real(f'{k}_x') == x)
        solver.add(z3.Real(f'{k}_y') == y)

    for k, src, dx, dy in relative:
        solver.add(z3.Real(f'{k}_x') == z3.Real(f'{src}_x') + dx)
        solver.add(z3.Real(f'{k}_y') == z3.Real(f'{src}_y') + dy)

    for k, src1, src2 in between:
        solver.add(
            z3.Real(f'{k}_x') * 2 ==
            (z3.Real(f'{src1}_x') + z3.Real(f'{src2}_x')),
        )
        solver.add(
            z3.Real(f'{k}_y') * 2 ==
            (z3.Real(f'{src1}_y') + z3.Real(f'{src2}_y')),
        )

    assert solver.check() == z3.sat
    model = solver.model()

    x_x = model[z3.Real('X_x')]
    x_y = model[z3.Real('X_y')]

    return f'{x_x},{x_y}'


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('data_file', nargs='?', default=INPUT_TXT)
    args = parser.parse_args()

    with open(args.data_file) as f, support.timing():
        print(compute(f.read()))

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
