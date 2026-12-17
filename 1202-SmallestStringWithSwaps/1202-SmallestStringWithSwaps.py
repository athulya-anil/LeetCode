# Last updated: 17/12/2026, 11:27:47
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        graph = defaultdict(list)
        visited = set()
        s_list = list(s)

        for u, v in pairs:
            graph[u].append(v)
            graph[v].append(u)

        for i in range(len(s)):
            if i in visited:
                continue

            stack = [i]
            indices = []
            visited.add(i)

            while stack:
                node = stack.pop()
                indices.append(node)

                for neighbor in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

            indices.sort()
            chars = sorted(s[j] for j in indices)

            for j, char in zip(indices, chars):
                s_list[j] = char

        return "".join(s_list)