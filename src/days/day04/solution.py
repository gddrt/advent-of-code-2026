from functools import reduce


def get_input() -> list[str]:
    with open("input.txt", "r") as f:
        lines = [line.strip() for line in f]

    return lines


def find_shortest_sequence(barcode: str) -> int:
    # The minimum possible solution will be max(1, unique letters)
    # Don't count ?
    min_solution = len({*barcode.replace("?", "")})
    if min_solution <= 1:
        return 1

    # The maximum solution is the entire length of the string
    max_solution = len(barcode)

    # Starting from the minimum length, iterate through all possibilities
    for i in range(min_solution, max_solution):
        # Start with a string of wildcards of length i
        # Iterate through each letter in the barcode
        used = ["?" for x in range(i)]
        for ix, j in enumerate(barcode):
            # ? can be anything, so skip it
            if j == "?":
                continue

            # We have a non-? character
            if used[ix % i] == "?":
                # We haven't used this character in our substring yet,
                # so use it
                used[ix % i] = j
                continue
            elif used[ix % i] == j:
                # This character matches our substring, so continue
                continue
            else:
                # One letter in substring of length i would have to be
                # two different values, so it's not possible.
                # Check the next value of i instead
                break
        else:
            # We can make a valid answer of length i
            return i

    # No solutions found. The only solution is full barcode length.
    return max_solution


def part_one() -> int:
    # Add up the sequence length for each barcode in the input
    return reduce(lambda a, x: a + find_shortest_sequence(x), get_input(), 0)


def part_two() -> int:
    # Well, it's not optimal, but input is not long enough to be a problem
    return find_shortest_sequence("".join(get_input()))
