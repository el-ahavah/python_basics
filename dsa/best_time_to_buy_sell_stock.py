"""DSA Exercise: Best Time to Buy and Sell Stock.

Given daily stock prices, find the maximum profit from one buy followed
by one sell. Return 0 when no positive profit is possible.
"""


def max_profit(prices: list[int]) -> int:
    """Return the maximum possible profit from one transaction."""
    if len(prices) < 2:
        return 0

    lowest_price = prices[0]
    best_profit = 0

    for price in prices[1:]:
        best_profit = max(best_profit, price - lowest_price)
        lowest_price = min(lowest_price, price)

    return best_profit


def main() -> None:
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
    print(max_profit([7, 6, 4, 3, 1]))    # 0


if __name__ == "__main__":
    main()


# Time: O(n), because prices are checked once.
# Space: O(1), because only two values are tracked.
