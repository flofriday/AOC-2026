from functools import reduce
import sys


def sorted_occurences(content: str) -> list[tuple[int, int]]:
    lines = content.splitlines()

    numbers = [int(l) for l in lines]

    occurences: dict[int, int] = dict()
    for num in numbers:
        occurences[num] = occurences.get(num, 0) + 1

    sorted_list = [i for i in occurences.items()]
    sorted_list.sort(key=lambda t: t[1], reverse=True)
    return sorted_list


def part1(content: str, verbose: bool = False):
    sorted_list = sorted_occurences(content)

    results = sorted_list[:3]

    final = reduce(lambda a, b: a * b, [t[0] for t in results], 1)
    print(final)


def part2(content: str, verbose: bool = False):
    sorted_list = sorted_occurences(content)
    results = sorted_list[-3:]
    final = reduce(lambda a, b: a * b, [t[0] for t in results], 1)
    print(final)
