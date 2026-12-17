# Last updated: 17/12/2026, 11:25:21
class Solution(object):
    def minimumSize(self, nums, maxOperations):
        """
        :type nums: List[int]
        :type maxOperations: int
        :rtype: int
        """
        def can_split(m):
            op=0
            for n in nums:
                t = (n+m-1)//m
                op+=t-1

            if op>maxOperations:
                return False
            else:
                return True        

        beg=1
        end=max(nums)
        while beg<end:
            mid=(beg+end)//2
            if can_split(mid) == False:
                beg=mid+1
            else:
                end=mid
        return end            
