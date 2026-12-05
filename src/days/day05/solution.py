import re
from math import floor


def get_input() -> list[str]:
    with open("input.txt", "r") as f:
        return f.read().strip().split(" ")


# Button definitions
# All buttons have (i)nitial value and arguments
def append(i: int, x: int) -> int:
    return i * 10 + x


def multiply(i: int, x: int) -> int:
    return i * x


def divide(i: int, x: int) -> int:
    return floor(i / x)


def replace(i: int, x: int, y: int) -> int:
    return int(str(i).replace(str(x), str(y)))


def octal(i: int) -> int:
    # oct(int) returns a string of format "0o123"
    return int(oct(i)[2:])


def backspace(i: int) -> int:
    return floor(i / 10)


class Button:
    def __init__(self, func, *args):
        self.args = args
        self.func = func

    def exec(self, value):
        return self.func(value, *self.args)


def get_buttons() -> list[Button]:
    """
    Parse the input and return a list of Button instances
    """
    buttons = []
    for button in get_input():
        if button == "[oct]":
            buttons.append(Button(octal))
            continue
        if button == "[bksp]":
            buttons.append(Button(backspace))
            continue

        # Regex parses out (digit)? (symbol)? (digit).
        # First two match groups are optional.
        matches = re.match(r"^\[(\d+)?(\*|/|->)?(\d+)\]$", button)
        if matches[2] == "*":
            buttons.append(Button(multiply, int(matches[3])))
            continue
        if matches[2] == "/":
            buttons.append(Button(divide, int(matches[3])))
            continue
        if matches[2] == "->":
            buttons.append(Button(replace, int(matches[1]), int(matches[3])))
            continue
        # No symbol means it's the append button, eg. [1]
        buttons.append(Button(append, int(matches[3])))

    return buttons


def part_one() -> int:
    # Parse input and generate buttons
    buttons = get_buttons()

    # Track all unique values
    values_found = set()

    for a in buttons:
        values_found.add(a.exec(0))
        for b in buttons:
            values_found.add(b.exec(a.exec(0)))
            for c in buttons:
                # There is probably a smarter way to chain these
                values_found.add(c.exec(b.exec(a.exec(0))))

    return sum(values_found)


def part_two() -> int:
    buttons = get_buttons()
    values_found = {0}

    # Add each new value to a stack
    # For each item in the stack, run each button against it
    new_values = [0]

    def evaluate_buttons(value):
        for next_button in buttons:
            result = next_button.exec(value)
            if result > 9999:
                # Operations that would exceed four digits do nothing
                # In that case we can stop evaluating this branch
                continue

            if result in values_found:
                # We already have this value, abort
                continue

            # We found a new value, save it and add to stack
            values_found.add(result)
            new_values.append(result)

    while len(new_values) > 0:
        evaluate_buttons(new_values.pop())

    return sum(values_found)
