def parse_input() -> dict[str, set[str]]:
    all_connections: dict[str, set[str]] = {}

    def add_or_set(key: str, values: set[str]):
        """
        Upsert into all_connections
        """
        try:
            all_connections[key].update(values)
        except KeyError:
            all_connections[key] = values

    def parse_line(line: str) -> (str, list[str]):
        """
        Parse an input line into the node and its list of connections
        """
        node, connections = line.strip().split("-")
        return (node, {x for x in connections.split(",")})

    with open("input.txt", "r") as f:
        """
        Iterate through input, storing all connections in one map
        Remember to save the connection to both nodes
        """
        for line in f:
            node, connections = parse_line(line)
            add_or_set(node, connections)
            for connected in connections:
                add_or_set(connected, {node})

        return all_connections


def get_grid_distances() -> dict[str, int]:
    """
    This can be solved by applying Djikstra's algorithm.
    Assume the lights are in a square grid.
    The center light is the one orthagonally furthest from the corners.
    Corners can be identified by having only two connections.
    Use each corner as a start point (d = 0), and each connection
    a distance of 1.
    """

    distances: dict[str, int] = {}
    all_connections = parse_input()

    # Our starting stack are the four corners.
    stack = {k for k, v in all_connections.items() if len(v) == 2}
    for k in stack:
        distances[k] = 0

    while len(stack) > 0:
        node = stack.pop()
        next_node_distance = distances[node] + 1

        # Evaluate each connection
        for connection in all_connections[node]:
            # We have not recorded this connected node yet
            # Record and add to stack
            if connection not in distances:
                # It's one more than the current node's distance
                distances[connection] = next_node_distance
                stack.add(connection)
            elif distances[connection] <= next_node_distance:
                # We have an equally, or more efficient route
                # to the given node saved already, so ignore this.
                continue

            # We discovered a more efficient route to the given node,
            # so we should add it back to the stack
            distances[connection] = next_node_distance
            stack.add(connection)

    return distances


def part_one() -> str:
    # After evaluating our input, the center will be the single node
    # with the greatest distance.

    return max(get_grid_distances().items(), key=lambda x: x[1])[0]


def part_two():
    pass
