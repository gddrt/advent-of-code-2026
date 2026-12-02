def get_input() -> str:
    with open("input.txt", "r") as f:
        waypoints = f.read()
    return waypoints


# Waypoints are in repeating ROYGBV order
# Generate index map
INDEXES = {v: ix for ix, v in enumerate("roygbv")}


def part_one() -> int:
    """
    Walk through the list of waypoints, tallying distance traveled
    """

    # We start on Red
    last_waypoint = "r"

    # Count total steps
    total_steps = 0

    for waypoint in get_input():
        # Distance is the difference between next index and last index.
        # It should not be negative, it should wrap around, hence modulo.
        # It should not be 0 -- we should go to the next waypoint,
        # so in that case it should be 6.
        distance_traveled = ((INDEXES[waypoint] - INDEXES[last_waypoint]) % 6) or 6

        # Tally distance
        total_steps += distance_traveled
        last_waypoint = waypoint

    return total_steps


def part_two() -> int:
    """
    Using the optimal rearranging strategy,
    each duplicated waypoint is worth a distance of 6

    We can start by counting each waypoint as 6,
    then calculating the distance "lost" by switching colors.
    """

    waypoints = get_input()
    max_distance = len(waypoints) * 6

    # We don't care how many of each color, just how many unique colors
    colors = set(waypoints)

    # We start on a red one, doesn't matter if any exist in the input
    last_color = INDEXES["r"]
    color_indexes = [v for k, v in INDEXES.items() if k in colors and k != "r"]

    # Reverse order because we always want to switch to the next furthest color
    for x in reversed(color_indexes):
        # Distance between colors
        distance = x - last_color

        # "Penalty" is difference between 6 (ie. distance between two
        # waypoints of the same color) and distance actually traveled
        penalty = (6 - distance) % 6

        # Subtract lost difference from optimal
        max_distance -= penalty
        # Track last color
        last_color = x

    return max_distance
