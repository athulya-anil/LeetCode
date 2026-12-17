# Last updated: 17/12/2026, 11:28:22
from collections import Counter
class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        a1=Counter(arr1)
        r=[]
        for char in arr2:
            if char in a1:
                r.extend([char]*a1[char])
                del a1[char]

        if a1:
            for i in sorted(a1.keys()):
                r.extend([i]*a1[i])
                
        return (r)   

        