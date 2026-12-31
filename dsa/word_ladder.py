"""Word Ladder: shortest word transformation using BFS."""
from collections import defaultdict, deque


def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:
    if begin_word == end_word:
        return 1
    if end_word not in word_list:
        return 0
    buckets: dict[str, list[str]] = defaultdict(list)
    for word in set(word_list) | {begin_word}:
        for i in range(len(word)):
            buckets[word[:i] + "*" + word[i+1:]].append(word)
    queue = deque([(begin_word, 1)])
    visited = {begin_word}
    while queue:
        word, depth = queue.popleft()
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i+1:]
            for neighbor in buckets[pattern]:
                if neighbor == end_word:
                    return depth + 1
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, depth + 1))
            buckets[pattern] = []
    return 0


def main() -> None:
    print(ladder_length("hit", "cog", ["hot","dot","dog","lot","log","cog"]))


if __name__ == "__main__":
    main()

# Time: O(N * L^2). Space: O(N * L).
