# Last updated: 19/12/2026, 22:17:05
1class Solution(object):
2    def fib(self, n):
3        """
4        :type n: int
5        :rtype: int
6        """
7        if n <=1:
8            return n
9        return self.fib(n-1)+self.fib(n-2)    