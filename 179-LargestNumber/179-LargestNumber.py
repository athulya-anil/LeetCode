# Last updated: 17/12/2026, 11:34:24
from functools import cmp_to_key
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        l=[str(s) for s in nums]    

        def cmp(a,b):
            if a+b > b+a:
                return -1
            elif b+a > a+b:
                return 1
            else:
                return 0    

        s1=sorted(l,key=cmp_to_key(cmp))      

        if max(l) == '0':
            return '0'  
        else:           
            return ''.join(s for s in s1)

   