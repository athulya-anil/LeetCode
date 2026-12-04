# Last updated: 03/12/2026, 19:37:27
1class Solution:
2    def firstMatchingIndex(self, s: str) -> int:
3        s1=[]
4        for char in s:
5            s1.append(char)
6        n=len(s1)    
7        for i in range(0,n):
8            if s1[i] == s1[n-i-1]:
9                return i
10        return -1        
11
12        