# Last updated: 17/12/2026, 11:23:26
import math
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        def prod(arr):
            p=1
            for a in arr:
                p*=a
            return p

        def gcd_v(arr):    
            return math.gcd(*arr) 

        def lcm_v(arr):     
            ans= math.lcm(*arr) 
            return ans

        left=0
        right=1
        res=0
        while right<len(nums):
            curr=nums[left:right+1]
            if prod(curr) == lcm_v(curr) * gcd_v(curr):
                res=max(res,len(curr))
                right+=1
                curr=nums[left:right]
            else:
                left+=1      
        return res      

        