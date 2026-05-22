"""
Week 11: Midnight Monster Delivery

Implement Dijkstra's algorithm using a heap-based priority queue.

Rules:
- Use Python 3.11+.
- Use the standard library only.
- Use heapq for the priority queue.
- Edge weights must be positive.
"""

from math import inf
import heapq


HAUNTED_CITY = {
    "Crypt Kitchen": {
        "Fog Alley": 2,
        "Bone Bridge": 5,
    },
    "Fog Alley": {
        "Moon Bridge": 1,
        "Goblin Market": 6,
    },
    "Bone Bridge": {
        "Goblin Market": 2,
    },
    "Moon Bridge": {
        "Werewolf Den": 5,
        "Goblin Market": 3,
    },
    "Goblin Market": {
        "Vampire Tower": 5,
    },
    "Werewolf Den": {
        "Vampire Tower": 2,
    },
    "Vampire Tower": {},
}


def validate_haunted_map(graph: dict[str, dict[str, int]]) -> None:
    """Raise ValueError if the haunted map is invalid."""

    if not isinstance(graph, dict):
        raise ValueError("Graph must be a dictionary.")

    for node, neighbors in graph.items():

        if not isinstance(neighbors, dict):
            raise ValueError(f"Neighbors for '{node}' must be a dictionary.")

        for neighbor, weight in neighbors.items():

            if neighbor not in graph:
                raise ValueError(
                    f"Neighbor '{neighbor}' does not exist in graph."
                )

            if not isinstance(weight, (int, float)):
                raise ValueError(
                    f"Weight from '{node}' to '{neighbor}' must be numeric."
                )

            if weight <= 0:
                raise ValueError(
                    f"Weight from '{node}' to '{neighbor}' must be positive."
                )


def monster_delivery_costs(
    graph: dict[str, dict[str, int]],
    start: str,
) -> dict[str, float]:
    """Return the cheapest delivery cost from start to every location."""

    validate_haunted_map(graph)

    if start not in graph:
        raise ValueError("Starting location does not exist.")

    distances = {node: inf for node in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_cost, current_node = heapq.heappop(priority_queue)

        if current_cost > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():

            new_cost = current_cost + weight

            if new_cost < distances[neighbor]:

                distances[neighbor] = new_cost

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    return distances


def shortest_monster_delivery(
    graph: dict[str, dict[str, int]],
    start: str,
    target: str,
) -> tuple[float, list[str]]:
    """Return the cheapest cost and path from start to target."""

    try:
        validate_haunted_map(graph)
    except ValueError:
        return (inf, [])

    if start not in graph or target not in graph:
        return (inf, [])

    if start == target:
        return (0, [start])

    distances = {node: inf for node in graph}
    distances[start] = 0

    previous = {}

    priority_queue = [(0, start)]

    while priority_queue:

        current_cost, current_node = heapq.heappop(priority_queue)

        if current_cost > distances[current_node]:
            continue

        if current_node == target:
            break

        for neighbor, weight in graph[current_node].items():

            new_cost = current_cost + weight

            if new_cost < distances[neighbor]:

                distances[neighbor] = new_cost
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    if distances[target] == inf:
        return (inf, [])

    path = []
    current = target

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return (distances[target], path)


def best_next_monster_stop(
    graph: dict[str, dict[str, int]],
    start: str,
    targets: list[str],
) -> tuple[str, float]:
    """Return the reachable target with the cheapest delivery cost."""

    try:
        costs = monster_delivery_costs(graph, start)
    except ValueError:
        return ("", inf)

    best_target = ""
    best_cost = inf

    for target in targets:

        if target not in costs:
            continue

        if costs[target] < best_cost:
            best_target = target
            best_cost = costs[target]

    return (best_target, best_cost)


if __name__ == "__main__":

    print("=== Cheapest Delivery Costs ===")
    costs = monster_delivery_costs(
        HAUNTED_CITY,
        "Crypt Kitchen"
    )

    for location, cost in costs.items():
        print(f"{location}: {cost}")

    print("\n=== Shortest Delivery Path ===")
    cost, path = shortest_monster_delivery(
        HAUNTED_CITY,
        "Crypt Kitchen",
        "Vampire Tower"
    )

    print("Cost:", cost)
    print("Path:", " -> ".join(path))

    print("\n=== Best Next Monster Stop ===")
    target, cost = best_next_monster_stop(
        HAUNTED_CITY,
        "Crypt Kitchen",
        ["Werewolf Den", "Vampire Tower", "Ghost Harbor"]
    )

    print("Best Target:", target)
    print("Cost:", cost)