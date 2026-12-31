"""Network Delay Time: Dijkstra shortest paths with a min-heap."""
import heapq


def network_delay_time(times: list[list[int]], n: int, source: int) -> int:
    graph: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
    for start, end, weight in times:
        graph[start].append((end, weight))
    distances = [float("inf")] * (n + 1)
    distances[source] = 0
    heap = [(0, source)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance > distances[node]:
            continue
        for neighbor, weight in graph[node]:
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(heap, (candidate, neighbor))
    answer = max(distances[1:])
    return -1 if answer == float("inf") else int(answer)


def main() -> None:
    print(network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2))


if __name__ == "__main__":
    main()

# Time: O((V + E) log V). Space: O(V + E).
