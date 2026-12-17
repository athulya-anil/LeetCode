# Last updated: 17/12/2026, 11:27:48
from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(a, b, c)

        def feasible(x):
            count = (
                x // a + x // b + x // c
                - x // ab - x // bc - x // ac
                + x // abc
            )
            return count >= n

        left, right = 1, n * min(a, b, c)

        while left < right:
            mid = (left + right) // 2

            if feasible(mid):
                right = mid
            else:
                left = mid + 1

        return left