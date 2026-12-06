# Last updated: 05/12/2026, 21:08:37
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        seen={}
4        for i, n in enumerate(nums):
5            if (target-n) in seen:
6                return [seen[target-n],i]
7            seen[n]=i    
8
9
10        