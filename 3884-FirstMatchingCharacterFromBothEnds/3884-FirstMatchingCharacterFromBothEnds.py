# Last updated: 17/12/2026, 11:22:58
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)    
        for i in range(0,(n//2)+1):
            if s[i] == s[n-i-1]:
                return i
        return -1        

        