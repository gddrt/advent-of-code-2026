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


def get_grid_distances(
    all_connections: dict[str, set[str]], origins: set[str]
) -> dict[str, int]:
    """
    Given a list of connections (our input), and a set of origins
    (IDs corresponding to distance 0), calculate the orthagonal distance
    of each node ID from its nearest origin.
    """
    distances: dict[str, int] = {}

    # Our starting stack are the four corners.
    stack = {*origins}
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
    # with the greatest distance from the corners.
    # Corners can be identified by having only two connected nodes.

    connections = parse_input()
    origins = {k for k, v in connections.items() if len(v) == 2}

    return max(get_grid_distances(connections, origins).items(), key=lambda x: x[1])[0]


def part_two():
    """
    We can use triangulation. We have three nodes with known coordinates.
    Get the orthagonal distance of our target node from each of the known three.
    Given the orthagonal distances, generate three lists of each possible coordinate.
    The solution will be the point that intersects all three.
    """

    possible_coordinates: list[set[str]] = []
    known_coordinates: dict[str, (int, int)] = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    connections = parse_input()

    for node_id, (x, y) in known_coordinates.items():
        distances = get_grid_distances(connections, node_id)
        distance = distances["2026"]
        print(distance, node_id, distances["1"], distances["2"], distances["3"])
        possibilities = set()
        for i in range(distance + 1):
            inv = distance - i
            possibilities.update(
                {
                    f"{x + i},{y + inv}",
                    f"{x - i},{y + inv}",
                    f"{x + i},{y - inv}",
                    f"{x - i},{y - inv}",
                }
            )
        possible_coordinates.append(possibilities)

    # This doesn't quite work, it returns 8 possible solutions!
    return set.intersection(*possible_coordinates)
