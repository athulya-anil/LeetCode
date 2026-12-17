# Last updated: 17/12/2026, 11:29:57
class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        m=len(matrix)
        n=len(matrix[0])

        res = [[0]*m for _ in range(n)]

        for i in range(m):
            for j in range(n):
                res[j][i]=matrix[i][j]
        return res        