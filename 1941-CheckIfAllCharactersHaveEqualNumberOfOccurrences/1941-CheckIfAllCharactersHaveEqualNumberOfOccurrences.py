# Last updated: 17/12/2026, 11:24:45
from collections import Counter
class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        s=Counter(s)
        s1=set(s.values())

        return len(s1)==1 
        