# Last updated: 01/12/2026, 18:56:34
1from math import lcm
2
3class Solution:
4    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
5
6        ab = lcm(a, b)
7        bc = lcm(b, c)
8        ac = lcm(a, c)
9        abc = lcm(a, b, c)
10
11        def feasible(x):
12            count = (
13                x // a + x // b + x // c
14                - x // ab - x // bc - x // ac
15                + x // abc
16            )
17            return count >= n
18
19        left, right = 1, n * min(a, b, c)
20
21        while left < right:
22            mid = (left + right) // 2
23
24            if feasible(mid):
25                right = mid
26            else:
27                left = mid + 1
28
29        return left