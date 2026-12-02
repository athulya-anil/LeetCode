# Last updated: 02/12/2026, 18:41:36
1from collections import defaultdict
2
3class Solution:
4    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
5
6        graph = defaultdict(list)
7        visited = set()
8        s_list = list(s)
9
10        for u, v in pairs:
11            graph[u].append(v)
12            graph[v].append(u)
13
14        for i in range(len(s)):
15            if i in visited:
16                continue
17
18            stack = [i]
19            indices = []
20            visited.add(i)
21
22            while stack:
23                node = stack.pop()
24                indices.append(node)
25
26                for neighbor in graph[node]:
27                    if neighbor not in visited:
28                        visited.add(neighbor)
29                        stack.append(neighbor)
30
31            indices.sort()
32            chars = sorted(s[j] for j in indices)
33
34            for j, char in zip(indices, chars):
35                s_list[j] = char
36
37        return "".join(s_list)