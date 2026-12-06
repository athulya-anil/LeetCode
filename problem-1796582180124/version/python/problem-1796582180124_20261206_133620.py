# Last updated: 06/12/2026, 13:36:20
1class Solution:
2    def simulateArray(self, nums: list[int], k: int) -> list[int]:
3        while k>0:
4            updated = nums.copy()    
5            for i in range(0,len(nums)):
6                if i>0 and nums[i]>nums[i-1]:
7                    updated[i]+=1
8                if i<len(nums)-1 and nums[i]<=nums[i+1]:
9                    updated[i]-=1
10            nums=updated       
11            k-=1
12        return nums     
13        