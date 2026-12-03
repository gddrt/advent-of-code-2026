def get_input() -> list[str]:
    with open("input.txt", "r") as f:
        grid = [x.strip() for x in f]

    return grid


def get_max(grid: list[list[str]]) -> (int, int):
    """
    Get the maximum dimensions of the grid
    """
    return (len(grid), len(grid[0]))


def part_one() -> int:
    # Get the grid and iterate through it
    grid = get_input()
    x_max, y_max = get_max(grid)

    square_count = 0

    for x in range(x_max):
        for y in range(y_max):
            # If the tile is not a tree, continue
            if grid[x][y] != "#":
                continue

            # Tile is a tree. Look for more trees in the same row.
            for xa in range(x + 1, x_max):
                if grid[xa][y] != "#":
                    continue

                # Second tree found. Take the distance between the two trees.
                offset = xa - x

                # In case input is not square -- ensure we are not looking out of y-range
                if y + offset >= y_max:
                    # We're already out of y-range, the next tree won't be any closer
                    # Move on to next row
                    break

                # If there are two trees exactly <offset> trees below the first two,
                # then it's a square
                if grid[x][y + offset] == "#" and grid[xa][y + offset] == "#":
                    square_count += 1

    return square_count


def part_two() -> int:
    """
    Part two will require a different approach.
    We need to make a list of coordinates of all the trees.
    The order doesn't actually matter, but the order should not change.
    Then we iterate through every combination of two trees.
    We basically trace a line from tree A to B, then rotate that line
    90 degrees and check if there's a tree at the next two coordinates.
    """

    # Coordinate map, stored as "x,y": (x,y)
    trees = {}
    square_count = 0

    # Get the grid and iterate through it, building a list of trees
    grid = get_input()
    x_max, y_max = get_max(grid)

    for x in range(x_max):
        for y in range(y_max):
            if grid[x][y] == "#":
                trees[f"{x},{y}"] = (x, y)

    tree_values = list(trees.values())

    # Iterate through all the trees
    for i in range(len(tree_values) - 1):
        for j in range(i + 1, len(tree_values)):
            # Get the co-ordinates of the two trees
            ix, iy = tree_values[i]
            jx, jy = tree_values[j]

            # We'll avoid re-counting the same square, by only
            # following lines progressing in a certain direction.
            if ix >= jx or iy > jy:
                continue

            # Get the difference between the two points
            diffx, diffy = (jx - ix, jy - iy)

            # From point B, rotate the line 90 degrees and follow it to C.
            # Repeat for C to D.
            kx, ky = jx - diffy, jy + diffx
            lx, ly = kx - diffx, ky - diffy

            # If both points are in our tree map, we have a square.
            if f"{kx},{ky}" in trees and f"{lx},{ly}" in trees:
                square_count += 1

    return square_count
