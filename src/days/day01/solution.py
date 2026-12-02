from collections import Counter
from math import prod


def solution(descending: bool) -> int:
    with open("input.txt", "r") as f:
        lines = [int(x) for x in f]

    # Use python's Counter, generating a dict of key: count
    # Create a list of tuples of (key, count)
    counts = [(k, v) for k, v in Counter(lines).items()]

    # Sort by frequency -- descending for part 1, ascending for part 2
    # Take the top 3
    tops = sorted(counts, key=lambda x: x[1], reverse=descending)[0:3]

    # Multiply their IDs together for the solution
    return prod([x[0] for x in tops])


def part_one() -> int:
    return solution(True)


def part_two() -> int:
    return solution(False)
