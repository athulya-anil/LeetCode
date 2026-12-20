# Last updated: 19/12/2026, 21:17:21
1class Solution(object):
2    def fib(self, n):
3        a,b=0,1
4        sum1=0
5        while n>0:
6            sum1+=a
7            a,b=b,a+b
8            n-=1
9        return a        
10
11
12      