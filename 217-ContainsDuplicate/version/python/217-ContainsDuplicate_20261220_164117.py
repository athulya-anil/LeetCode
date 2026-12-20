# Last updated: 20/12/2026, 16:41:17
1class Solution(object):
2    def containsDuplicate(self, nums):
3        """
4        :type nums: List[int]
5        :rtype: bool
6        """
7        set1=set(nums)
8        if len(set1) < len(nums):
9            return True
10        return False    