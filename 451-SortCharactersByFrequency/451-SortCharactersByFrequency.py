# Last updated: 17/12/2026, 11:31:49
from collections import Counter
class Solution:
    def frequencySort(self, s: str) -> str:
        freq=Counter(s)
        l=[]
        s1=sorted(freq.keys(),key=lambda x: (-freq[x]))
        for char in s1:
            l.append(char * freq[char])
        return "".join(s for s in l)
        