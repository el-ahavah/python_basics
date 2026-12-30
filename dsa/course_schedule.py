"""DSA Exercise: Course Schedule.

Determine whether prerequisites form a directed acyclic graph.
"""


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """Return True if every course can be completed."""
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, prerequisite in prerequisites:
        graph[prerequisite].append(course)
        indegree[course] += 1

    ready = [course for course in range(num_courses) if indegree[course] == 0]
    completed = 0
    while ready:
        current = ready.pop()
        completed += 1
        for following in graph[current]:
            indegree[following] -= 1
            if indegree[following] == 0:
                ready.append(following)
    return completed == num_courses


def main() -> None:
    print(can_finish(2, [[1, 0]]))  # True
    print(can_finish(2, [[1, 0], [0, 1]]))  # False


if __name__ == "__main__":
    main()

# Time: O(V + E). Space: O(V + E) for adjacency lists and indegrees.
