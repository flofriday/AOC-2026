from itertools import groupby
from collections.abc import Generator


def stepper_gen() -> Generator[str]:
    # Order is intentionally rotated by one
    order = "oygbv" + "r"

    while True:
        for c in order:
            yield c


stepper = stepper_gen()


def step():
    return next(stepper)


def distance(content: str) -> int:
    distance = 0
    for instruction in content.strip():
        while True:
            state = step()
            distance += 1
            if state == instruction:
                break

    return distance


def part1(content: str, verbose=False):
    print(distance(content))


def part2(content: str, verbose=False):
    order = "rvbgyo"

    occurces = dict()
    for c in content.strip():
        occurces[c] = occurces.get(c, 0) + 1

    result = "".join(c * occurces.get(c, 0) for c in order)
    if verbose:
        print(result)

    print(distance(result))
