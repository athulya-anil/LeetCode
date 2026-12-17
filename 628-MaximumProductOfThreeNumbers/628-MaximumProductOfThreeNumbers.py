# Last updated: 17/12/2026, 11:30:43
class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        top3=nums[-1]*nums[-2]*nums[-3]
        bottom2=nums[0]*nums[1]*nums[-1]
        return max(top3,bottom2)

        