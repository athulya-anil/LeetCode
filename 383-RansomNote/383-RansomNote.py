# Last updated: 17/12/2026, 11:32:10
from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        mag=Counter(magazine)

        for char in ransomNote:
            if char not in mag:
                return False
            elif mag[char]==1:
                del mag[char]
            else:
                mag[char]-=1

        return True                


        