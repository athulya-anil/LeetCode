# Last updated: 10/12/2026, 22:17:23
1class Solution:
2    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
3        m=len(matrix)
4        n=len(matrix[0])
5
6        res = [[0]*m for _ in range(n)]
7
8        for i in range(m):
9            for j in range(n):
10                res[j][i]=matrix[i][j]
11        return res        