"""DSA Exercise: Network Delay Time.

Find the time for a signal to reach every node in a weighted directed graph.
"""


import heapq


def network_delay_time(times: list[list[int]], n: int, source: int) -> int:
    """Return the maximum shortest-path distance, or -1 if some node is unreachable."""
    graph = [[] for _ in range(n + 1)]
    for start, end, weight in times:
        graph[start].append((end, weight))

    distances = [float("inf")] * (n + 1)
    distances[source] = 0
    queue = [(0, source)]

    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph[node]:
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(queue, (candidate, neighbor))

    longest = max(distances[1:])
    return -1 if longest == float("inf") else int(longest)


def main() -> None:
    print(network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2))  # 2


if __name__ == "__main__":
    main()

# Time: O((V + E) log V) with a binary heap. Space: O(V + E).
