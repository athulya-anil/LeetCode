# Last updated: 17/12/2026, 11:31:35
class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        total=0
        for i in range(0,len(nums),2):
            total += nums[i]
        return total    
