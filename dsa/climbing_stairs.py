"""DSA Exercise: Climbing Stairs.

You can climb either one or two steps at a time. Return the number of
distinct ways to reach the top of a staircase with n steps.
"""


def climb_stairs(n: int) -> int:
    """Return the number of ways to climb n steps.

    There is one way to climb zero steps (take no steps).
    Negative step counts are invalid.
    """
    if n < 0:
        raise ValueError("n must be zero or greater")

    one_step_before = 1
    two_steps_before = 1

    for _ in range(n):
        one_step_before, two_steps_before = (
            one_step_before + two_steps_before,
            one_step_before,
        )

    return one_step_before if n > 0 else 1


def main() -> None:
    print(climb_stairs(2))  # 2
    print(climb_stairs(3))  # 3
    print(climb_stairs(5))  # 8


if __name__ == "__main__":
    main()


# Time: O(n), because the loop runs once for each step.
# Space: O(1), because only two previous results are stored.
