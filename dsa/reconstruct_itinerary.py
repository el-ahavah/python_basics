"""Reconstruct an itinerary using every ticket exactly once."""


def find_itinerary(tickets: list[list[str]]) -> list[str]:
    """Return the lexicographically smallest valid route starting at JFK."""
    graph: dict[str, list[str]] = {}
    for origin, destination in tickets:
        graph.setdefault(origin, []).append(destination)
    for destinations in graph.values():
        destinations.sort(reverse=True)

    route: list[str] = []
    stack = ["JFK"]
    while stack:
        airport = stack[-1]
        if graph.get(airport):
            stack.append(graph[airport].pop())
        else:
            route.append(stack.pop())
    return route[::-1]


def main() -> None:
    tickets = [["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]
    print(find_itinerary(tickets))


if __name__ == "__main__":
    main()

# Time: O(E log E). Space: O(E).
