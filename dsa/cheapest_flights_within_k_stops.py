"""Cheapest Flights Within K Stops: bounded-edge shortest path."""


def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    """Return cheapest cost using at most k stops, or -1 when impossible."""
    infinity = float("inf")
    prices = [infinity] * n
    prices[src] = 0
    # At most k stops means at most k + 1 flight edges.
    for _ in range(k + 1):
        next_prices = prices.copy()
        for start, end, cost in flights:
            if prices[start] != infinity:
                next_prices[end] = min(next_prices[end], prices[start] + cost)
        prices = next_prices
    return -1 if prices[dst] == infinity else int(prices[dst])


def main() -> None:
    flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    print(find_cheapest_price(3, flights, 0, 2, 1))


if __name__ == "__main__":
    main()

# Time: O((K + 1) * E). Space: O(V).
