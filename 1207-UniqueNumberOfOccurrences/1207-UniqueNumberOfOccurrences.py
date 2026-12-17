# Last updated: 17/12/2026, 11:27:38
from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq=Counter(arr)
        seen=set()
        for value in freq.values():
            if value not in seen:
                seen.add(value)
            else:
                return False    
        return True
        