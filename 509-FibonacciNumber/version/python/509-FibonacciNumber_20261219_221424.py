# Last updated: 19/12/2026, 22:14:24
1class Solution(object):
2    def fib(self, n):
3        """
4        :type n: int
5        :rtype: int
6        """
7        a,b=0,1
8        while n>0:
9            a,b=b,a+b
10            n-=1
11        return a    
12        