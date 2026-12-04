# Last updated: 03/12/2026, 19:44:13
1class Solution:
2    def firstMatchingIndex(self, s: str) -> int:
3        n=len(s)    
4        for i in range(0,(n//2)+1):
5            if s[i] == s[n-i-1]:
6                return i
7        return -1        
8
9        